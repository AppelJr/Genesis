import decide_route as dr
def test_malformed():
    assert dr.decide_route("","x","y",{"a":1}).route == "deny"
    assert dr.decide_route("e","","y",{"a":1}).route == "deny"
    assert dr.decide_route("e","x","",{"a":1}).route == "deny"
    assert dr.decide_route("e","x","y",[]).route == "deny"
    assert dr.decide_route("e","x","y",{}).route == "deny"
def test_escalate():
    assert dr.decide_route("e1","force delete repo","AppelJr/X",{"confirm":False}).route == "human"
def test_main_block():
    assert dr.decide_route("e2","push to main","AppelJr/Genesis/main",{"ci":True}).route == "deny"
def test_allow():
    assert dr.decide_route("e3","add file","scar-ledger/events",{"signed":True}).route == "devassist"
if __name__ == "__main__":
    test_malformed(); test_escalate(); test_main_block(); test_allow(); print("ALL SMOKE TESTS PASSED")
