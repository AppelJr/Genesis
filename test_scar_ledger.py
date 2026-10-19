import scar_ledger as sl
TS = "2026-10-19T19:14:00Z"
def test_anchor():
    l = sl.ScarLedger(); assert len(l) == 0
def test_chain():
    l = sl.ScarLedger()
    e1 = l.append("genesis.created", "human", {"repo": "AppelJr/Genesis"}, TS)
    e2 = l.append("route.request", "grok", {"envelope_id": "env-001"}, TS)
    assert e1.prev == sl.GENESIS_HASH and e2.prev == e1.event_hash
    l.verify()
def test_tamper():
    l = sl.ScarLedger(); l.append("genesis.created", "human", {"repo": "AppelJr/Genesis"}, TS)
    l._events[0].payload["repo"] = "EVIL"
    try: l.verify(); assert False
    except sl.ChainBreak: pass
def test_prev_break():
    l = sl.ScarLedger(); l.append("a", "human", {}, TS); l._events[0].prev = "f"*64
    try: l.verify(); assert False
    except sl.ChainBreak: pass
if __name__ == "__main__":
    test_anchor(); test_chain(); test_tamper(); test_prev_break(); print("ALL SMOKE TESTS PASSED")
