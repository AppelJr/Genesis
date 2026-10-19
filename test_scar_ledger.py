"""Adversarial tests for SCAR integrity — full-event hashing."""
import json
from pathlib import Path

from scar_ledger import ScarLedger, ChainBreak, event_hash, SEED_DIGEST, GENESIS_PREV


def test_seed_digest_matches_audit():
    assert SEED_DIGEST == "11f6ee3af76fd96e05b6ef3b786395e37c288c26f22f6bc7c4dfd4f693a5ad6a"


def test_append_and_verify():
    led = ScarLedger()
    ev = led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    assert ev.seq == 0
    assert ev.prev == GENESIS_PREV
    led.verify()


def test_metadata_tamper_detected():
    """seq/ts/kind/actor changes must break verify()."""
    led = ScarLedger()
    led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    # Mutate via object replace — frozen dataclass, so rebuild list with bad actor
    from scar_ledger import ScarEvent

    bad = ScarEvent(
        seq=0,
        ts="2026-10-19T00:00:00Z",
        kind="test",
        actor="TAMPERED",
        payload={"k": 1},
        prev=GENESIS_PREV,
        event_hash=led._events[0].event_hash,  # old hash
    )
    led._events[0] = bad
    try:
        led.verify()
        assert False, "expected ChainBreak"
    except ChainBreak as e:
        assert "hash mismatch" in str(e)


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
    try:
        led.verify()
        assert False, "expected ChainBreak"
    except ChainBreak:
        pass


def test_durable_append(tmp_path: Path):
    led = ScarLedger(events_dir=tmp_path)
    led.append("test", "actor", {"k": 1}, "2026-10-19T00:00:00Z")
    files = list(tmp_path.glob("*.json"))
    assert len(files) == 1
    data = json.loads(files[0].read_text())
    assert data["seq"] == 0
    assert data["event_hash"] == led.latest().event_hash

    reloaded = ScarLedger.load_from_dir(tmp_path)
    assert len(reloaded) == 1
    reloaded.verify()


def test_sequence_continuity():
    led = ScarLedger()
    led.append("a", "x", {}, "t1")
    led.append("b", "x", {}, "t2")
    assert led._events[0].seq == 0
    assert led._events[1].seq == 1
    assert led._events[1].prev == led._events[0].event_hash
    led.verify()
