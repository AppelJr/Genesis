import task_envelope as te
def test_stable():
    e = te.TaskEnvelope("env-1","2026-10-19T19:14:00Z","human","create repo","AppelJr/Genesis",{"no_direct_push_main":True},"0"*64)
    assert e.digest() == e.digest() and len(e.digest()) == 64
def test_mutation():
    e = te.TaskEnvelope("env-1","2026-10-19T19:14:00Z","human","create repo","AppelJr/Genesis",{"no_direct_push_main":True},"0"*64)
    d = e.digest(); e.intent = "delete repo"; assert e.digest() != d
if __name__ == "__main__":
    test_stable(); test_mutation(); print("ALL SMOKE TESTS PASSED")
