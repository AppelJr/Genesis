"""SCAR ledger core for Genesis. Append-only, hash-chained, fail-closed.

Durable appends rehydrate and verify the on-disk chain under an exclusive
process lock. New records are published with exclusive hard-link creation
after the complete temporary file has been fsynced.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

GENESIS_PREV = "0" * 64
SEED_STRING = "sovereignty-one:genesis:origin-layer:v0"
SEED_DIGEST = hashlib.sha256(SEED_STRING.encode()).hexdigest()
_EVENT_FILE = re.compile(r"^([0-9]{8,})\.json$")


def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _load_json(raw: bytes) -> Any:
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_no_duplicate_keys)


def event_hash(prev: str, seq: int, ts: str, kind: str, actor: str, payload: dict) -> str:
    """Hash prev + canonical full event body (no event_hash field)."""
    body = {
        "seq": seq,
        "ts": ts,
        "kind": kind,
        "actor": actor,
        "payload": payload,
        "prev": prev,
    }
    return hashlib.sha256((prev + _canon(body)).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class ScarEvent:
    seq: int
    ts: str
    kind: str
    actor: str
    payload: dict
    prev: str
    event_hash: str

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True, ensure_ascii=False)


class ChainBreak(Exception):
    pass


class SignatureVerificationError(Exception):
    pass


class ScarLedger:
    """Append-only SCAR chain with optional durable storage.

    A durable append always reloads and verifies disk state while holding an
    exclusive process lock. Existing files are never overwritten. A crash
    before publication can leave an ignored .pending file, but cannot publish
    a partial .json event.
    """

    def __init__(self, events_dir: str | Path | None = None) -> None:
        self._events: list[ScarEvent] = []
        self._prev = GENESIS_PREV
        self._events_dir = Path(events_dir) if events_dir is not None else None
        if self._events_dir is not None:
            self._events_dir.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def _disk_lock(self) -> Iterator[None]:
        if self._events_dir is None:
            raise RuntimeError("durable ledger directory is not configured")
        try:
            import fcntl
        except ImportError as exc:
            raise RuntimeError("this platform lacks POSIX flock; refusing unsafe durable append") from exc

        lock_path = self._events_dir / ".ledger.lock"
        fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            try:
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)

    def _read_events_from_disk(self) -> list[ScarEvent]:
        if self._events_dir is None:
            raise RuntimeError("durable ledger directory is not configured")

        candidates: list[tuple[int, Path]] = []
        for path in self._events_dir.iterdir():
            if path.suffix != ".json":
                continue
            match = _EVENT_FILE.fullmatch(path.name)
            if match is None:
                raise ChainBreak(f"unexpected JSON file in ledger directory: {path.name}")
            if path.is_symlink() or not path.is_file():
                raise ChainBreak(f"ledger event is not a regular file: {path.name}")
            candidates.append((int(match.group(1)), path))

        candidates.sort(key=lambda item: item[0])
        events: list[ScarEvent] = []
        prev = GENESIS_PREV

        for expected_seq, (actual_seq, path) in enumerate(candidates):
            if actual_seq != expected_seq:
                raise ChainBreak(f"sequence gap or duplicate: expected {expected_seq:08d}.json, found {path.name}")
            try:
                data = _load_json(path.read_bytes())
                if not isinstance(data, dict):
                    raise ValueError("event root must be an object")
                ev = ScarEvent(
                    seq=data["seq"],
                    ts=data["ts"],
                    kind=data["kind"],
                    actor=data["actor"],
                    payload=data["payload"],
                    prev=data["prev"],
                    event_hash=data["event_hash"],
                )
            except Exception as exc:
                raise ChainBreak(f"cannot parse {path.name}: {exc}") from exc

            if type(ev.seq) is not int or ev.seq != expected_seq:
                raise ChainBreak(f"{path.name}: sequence field mismatch")
            if not isinstance(ev.ts, str) or not isinstance(ev.kind, str) or not isinstance(ev.actor, str):
                raise ChainBreak(f"{path.name}: invalid event metadata types")
            if not isinstance(ev.payload, dict) or not isinstance(ev.prev, str) or not isinstance(ev.event_hash, str):
                raise ChainBreak(f"{path.name}: invalid event payload/hash types")
            if ev.prev != prev:
                raise ChainBreak(f"{path.name}: predecessor mismatch")
            expected_hash = event_hash(ev.prev, ev.seq, ev.ts, ev.kind, ev.actor, ev.payload)
            if expected_hash != ev.event_hash:
                raise ChainBreak(f"{path.name}: event hash mismatch")
            events.append(ev)
            prev = ev.event_hash

        return events

    @staticmethod
    def _fsync_directory(directory: Path) -> None:
        fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    def _publish_exclusive(self, path: Path, content: bytes) -> None:
        if self._events_dir is None:
            raise RuntimeError("durable ledger directory is not configured")
        fd, temp_name = tempfile.mkstemp(prefix=".scar-", suffix=".pending", dir=self._events_dir)
        temp_path = Path(temp_name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            # link() is atomic and fails if the destination already exists.
            os.link(temp_path, path)
            os.unlink(temp_path)
            self._fsync_directory(self._events_dir)
        except Exception:
            try:
                temp_path.unlink(missing_ok=True)
            except OSError:
                pass
            raise

    @staticmethod
    def _validate_fields(kind: str, actor: str, payload: dict, ts: str) -> None:
        if not isinstance(kind, str) or not kind:
            raise ValueError("kind required")
        if not isinstance(actor, str) or not actor:
            raise ValueError("actor required")
        if not isinstance(payload, dict):
            raise ValueError("payload must be dict")
        if not isinstance(ts, str) or not ts:
            raise ValueError("ts required")
        # Fail before any durable mutation if the payload is not JSON encodable.
        _canon(payload)

    def append(self, kind: str, actor: str, payload: dict, ts: str) -> ScarEvent:
        self._validate_fields(kind, actor, payload, ts)

        if self._events_dir is None:
            seq = len(self._events)
            eh = event_hash(self._prev, seq, ts, kind, actor, payload)
            ev = ScarEvent(seq, ts, kind, actor, payload, self._prev, eh)
            self._events.append(ev)
            self._prev = eh
            return ev

        with self._disk_lock():
            # Never trust stale in-memory state for a durable append.
            self._events = self._read_events_from_disk()
            self._prev = self._events[-1].event_hash if self._events else GENESIS_PREV
            seq = len(self._events)
            eh = event_hash(self._prev, seq, ts, kind, actor, payload)
            ev = ScarEvent(seq, ts, kind, actor, payload, self._prev, eh)
            path = self._events_dir / f"{seq:08d}.json"
            content = (ev.to_json() + "\n").encode("utf-8")
            self._publish_exclusive(path, content)
            self._events.append(ev)
            self._prev = eh
            return ev

    def append_signed_event(
        self,
        event_path: str | Path,
        signature_path: str | Path,
        allowed_signers_path: str | Path,
        identity: str,
        namespace: str = "scar",
    ) -> ScarEvent:
        """Verify an OpenSSH-signed event bundle, then append it as evidence.

        The exact signed event bytes, signature bytes, and allowed_signers file
        are retained in the ledger payload (base64) for later independent
        verification. This method does not claim provider accounting accuracy.
        """
        if self._events_dir is None:
            raise RuntimeError("signed event ingestion requires durable ledger storage")
        if not identity or not namespace:
            raise ValueError("signer identity and namespace are required")
        if shutil.which("ssh-keygen") is None:
            raise SignatureVerificationError("ssh-keygen is unavailable")

        event_raw = Path(event_path).read_bytes()
        signature_raw = Path(signature_path).read_bytes()
        allowed_raw = Path(allowed_signers_path).read_bytes()
        try:
            event = _load_json(event_raw)
        except Exception as exc:
            raise ValueError(f"invalid signed event JSON: {exc}") from exc
        if not isinstance(event, dict):
            raise ValueError("signed event root must be an object")

        required = ("event_type", "actor", "timestamp")
        if any(not isinstance(event.get(key), str) or not event[key] for key in required):
            raise ValueError("signed event requires non-empty event_type, actor, and timestamp")
        try:
            datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("signed event timestamp must be ISO-8601") from exc

        command = [
            "ssh-keygen", "-Y", "verify",
            "-f", str(allowed_signers_path),
            "-I", identity,
            "-n", namespace,
            "-s", str(signature_path),
        ]
        result = subprocess.run(
            command,
            input=event_raw,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=20,
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).decode("utf-8", errors="replace").strip()
            raise SignatureVerificationError(f"OpenSSH signature verification failed: {detail}")

        payload = {
            "source_event": event,
            "source_event_raw_base64": base64.b64encode(event_raw).decode("ascii"),
            "source_event_sha256": hashlib.sha256(event_raw).hexdigest(),
            "signature_base64": base64.b64encode(signature_raw).decode("ascii"),
            "signature_sha256": hashlib.sha256(signature_raw).hexdigest(),
            "allowed_signers_base64": base64.b64encode(allowed_raw).decode("ascii"),
            "signer_identity": identity,
            "signature_namespace": namespace,
            "signature_verification": "PASS",
            "accounting_status": event.get("status", "UNSPECIFIED"),
        }
        return self.append(
            kind=event["event_type"],
            actor=event["actor"],
            payload=payload,
            ts=event["timestamp"],
        )

    def verify(self) -> None:
        prev = GENESIS_PREV
        for i, ev in enumerate(self._events):
            if ev.seq != i:
                raise ChainBreak(f"seq gap: expected {i}, got {ev.seq}")
            if ev.prev != prev:
                raise ChainBreak(f"seq {ev.seq}: prev mismatch")
            expected = event_hash(ev.prev, ev.seq, ev.ts, ev.kind, ev.actor, ev.payload)
            if expected != ev.event_hash:
                raise ChainBreak(f"seq {ev.seq}: hash mismatch (metadata or payload tampered)")
            prev = ev.event_hash

    def verify_disk(self) -> None:
        if self._events_dir is None:
            raise RuntimeError("durable ledger directory is not configured")
        with self._disk_lock():
            self._events = self._read_events_from_disk()
            self._prev = self._events[-1].event_hash if self._events else GENESIS_PREV
            self.verify()

    def latest(self) -> ScarEvent | None:
        return self._events[-1] if self._events else None

    def __len__(self) -> int:
        return len(self._events)

    @classmethod
    def load_from_dir(cls, events_dir: str | Path) -> "ScarLedger":
        ledger = cls(events_dir=events_dir)
        with ledger._disk_lock():
            ledger._events = ledger._read_events_from_disk()
            ledger._prev = ledger._events[-1].event_hash if ledger._events else GENESIS_PREV
            ledger.verify()
        return ledger
