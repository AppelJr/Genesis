"""Adversarial tests for SCAR integrity, durable append, and signed ingestion."""
import base64
import hashlib
import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from scar_ledger import (
    ScarLedger,
    ChainBreak,
    SignatureVerificationError,
    event_hash,
    SEED_DIGEST,
    GENESIS_PREV,
)


def test_seed_digest_matches_audit():
    assert SEED_DIGEST == "11f6ee3af76fd96e05b6ef3b786395e37c288c26f22f6bc7c4dfd4f693a5ad6a"


def test_append_and_verify():
    led = ScarLedger()
    ev = led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    assert ev.seq == 0
    assert ev.prev == GENESIS_PREV
    led.verify()


def test_metadata_tamper_detected():
    led = ScarLedger()
    led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    from scar_ledger import ScarEvent

    bad = ScarEvent(
        seq=0,
        ts="2026-10-19T00:00:00Z",
        kind="test",
        actor="TAMPERED",
        payload={"k": 1},
        prev=GENESIS_PREV,
        event_hash=led._events[0].event_hash,
    )
    led._events[0] = bad
    with pytest.raises(ChainBreak, match="hash mismatch"):
        led.verify()


def test_payload_tamper_detected():
    led = ScarLedger()
    led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    from scar_ledger import ScarEvent

    bad = ScarEvent(
        seq=0,
        ts="2026-10-19T00:00:00Z",
        kind="test",
        actor="actor",
        payload={"k": 999},
        prev=GENESIS_PREV,
        event_hash=led._events[0].event_hash,
    )
    led._events[0] = bad
    with pytest.raises(ChainBreak):
        led.verify()


def test_durable_append_and_reload(tmp_path: Path):
    led = ScarLedger(events_dir=tmp_path)
    first = led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    assert first.seq == 0
    reloaded = ScarLedger.load_from_dir(tmp_path)
    assert len(reloaded) == 1
    reloaded.verify_disk()
    assert reloaded.latest().event_hash == first.event_hash


def test_fresh_instance_rehydrates_before_append(tmp_path: Path):
    first = ScarLedger(events_dir=tmp_path)
    first_event = first.append("first", "actor", {"n": 1}, "2026-10-19T00:00:00Z")

    fresh = ScarLedger(events_dir=tmp_path)
    second_event = fresh.append("second", "actor", {"n": 2}, "2026-10-19T00:01:00Z")

    assert second_event.seq == 1
    assert second_event.prev == first_event.event_hash
    assert sorted(p.name for p in tmp_path.glob("*.json")) == ["00000000.json", "00000001.json"]
    assert len(ScarLedger.load_from_dir(tmp_path)) == 2


def test_tampered_disk_chain_blocks_append(tmp_path: Path):
    led = ScarLedger(events_dir=tmp_path)
    led.append("first", "actor", {"n": 1}, "2026-10-19T00:00:00Z")
    path = tmp_path / "00000000.json"
    data = json.loads(path.read_text())
    data["payload"]["n"] = 99
    path.write_text(json.dumps(data))

    with pytest.raises(ChainBreak, match="hash mismatch"):
        ScarLedger(events_dir=tmp_path).append("second", "actor", {}, "2026-10-19T00:01:00Z")
    assert not (tmp_path / "00000001.json").exists()


def test_sequence_gap_blocks_load_and_append(tmp_path: Path):
    (tmp_path / "00000001.json").write_text("{}")
    with pytest.raises(ChainBreak, match="sequence gap"):
        ScarLedger.load_from_dir(tmp_path)
    with pytest.raises(ChainBreak):
        ScarLedger(events_dir=tmp_path).append("x", "actor", {}, "t")


def test_existing_target_is_never_overwritten(tmp_path: Path):
    led = ScarLedger(events_dir=tmp_path)
    led.append("first", "actor", {}, "t1")
    original = (tmp_path / "00000000.json").read_bytes()
    with pytest.raises(ChainBreak):
        led._publish_exclusive(tmp_path / "00000000.json", b"replacement")
    assert (tmp_path / "00000000.json").read_bytes() == original


def test_concurrent_durable_appends_are_sequenced(tmp_path: Path):
    def append_one(n: int):
        return ScarLedger(events_dir=tmp_path).append(
            "concurrent", "actor", {"n": n}, f"2026-10-19T00:00:{n:02d}Z"
        )

    with ThreadPoolExecutor(max_workers=4) as pool:
        events = list(pool.map(append_one, range(4)))

    loaded = ScarLedger.load_from_dir(tmp_path)
    assert len(loaded) == 4
    assert sorted(ev.seq for ev in events) == [0, 1, 2, 3]
    loaded.verify_disk()


@pytest.mark.skipif(shutil.which("ssh-keygen") is None, reason="OpenSSH ssh-keygen unavailable")
def test_signed_event_ingestion_verifies_and_preserves_exact_bytes(tmp_path: Path):
    key = tmp_path / "id_ed25519"
    subprocess.run(
        ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    public_key = key.with_suffix(".pub").read_text().strip()
    allowed = tmp_path / "allowed_signers"
    allowed.write_text(f"Derek namespaces=\\"scar\\" {public_key}\\n")

    event_raw = (
        b'{\\n'
        b'  "event_type": "PROVIDER_INVOCATION",\\n'
        b'  "actor": "Derek Appel",\\n'
        b'  "timestamp": "2026-12-11T14:03:00Z",\\n'
        b'  "provider": "xai",\\n'
        b'  "model_id": "grok-4",\\n'
        b'  "input_tokens": 0,\\n'
        b'  "output_tokens": 0,\\n'
        b'  "retry_count": 0,\\n'
        b'  "correction_tokens": 0,\\n'
        b'  "evidence_ref": "device-scar-001",\\n'
        b'  "status": "PENDING_MEASUREMENT"\\n'
        b'}\\n'
    )
    event_path = tmp_path / "event.json"
    event_path.write_bytes(event_raw)
    signature_path = tmp_path / "event.json.sig"
    subprocess.run(
        ["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "scar", str(event_path)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    ledger_dir = tmp_path / "ledger"
    ledger = ScarLedger(events_dir=ledger_dir)
    ev = ledger.append_signed_event(event_path, signature_path, allowed, "Derek")

    assert ev.seq == 0
    assert ev.kind == "PROVIDER_INVOCATION"
    assert ev.actor == "Derek Appel"
    assert ev.payload["source_event_sha256"] == hashlib.sha256(event_raw).hexdigest()
    assert base64.b64decode(ev.payload["source_event_raw_base64"]) == event_raw
    assert ev.payload["signature_verification"] == "PASS"
    assert ev.payload["accounting_status"] == "PENDING_MEASUREMENT"
    reloaded = ScarLedger.load_from_dir(ledger_dir)
    assert reloaded.latest().event_hash == ev.event_hash


@pytest.mark.skipif(shutil.which("ssh-keygen") is None, reason="OpenSSH ssh-keygen unavailable")
def test_invalid_signature_is_rejected_without_append(tmp_path: Path):
    key = tmp_path / "id_ed25519"
    subprocess.run(
        ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    public_key = key.with_suffix(".pub").read_text().strip()
    allowed = tmp_path / "allowed_signers"
    allowed.write_text(f"Derek namespaces=\\"scar\\" {public_key}\\n")
    event_path = tmp_path / "event.json"
    event_path.write_text(json.dumps({
        "event_type": "PROVIDER_INVOCATION",
        "actor": "Derek Appel",
        "timestamp": "2026-12-11T14:03:00Z",
    }))
    wrong_key = tmp_path / "wrong"
    subprocess.run(
        ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(wrong_key)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    subprocess.run(
        ["ssh-keygen", "-Y", "sign", "-f", str(wrong_key), "-n", "scar", str(event_path)],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    ledger_dir = tmp_path / "ledger"
    ledger = ScarLedger(events_dir=ledger_dir)
    with pytest.raises(SignatureVerificationError):
        ledger.append_signed_event(event_path, event_path.with_suffix(".json.sig"), allowed, "Derek")
    assert list(ledger_dir.glob("*.json")) == []
