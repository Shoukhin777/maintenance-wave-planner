# Created and owned by Shoukhin.
import unittest
from tool import plan
def n(i,d,services=None,up=True):
    return {"id":i,"domain":d,"services":["api"] if services is None else services,"online":up}
class Tests(unittest.TestCase):
    def test_availability(self):
        r=plan([n("a","x"),n("b","y"),n("c","z")],{"api":2},["a","b","c"],3)
        self.assertEqual([w["targets"] for w in r["waves"]],[["a"],["b"],["c"]])
        self.assertFalse(r["unplaced"])
    def test_domain(self):
        r=plan([n("a","x"),n("b","x"),n("c","y")],{"api":1},["c","b","a"],3)
        self.assertEqual([w["targets"] for w in r["waves"]],[["a","c"],["b"]])
    def test_offline(self):
        r=plan([n("a","x"),n("b","y"),n("c","z",up=False)],{"api":2},["a","b"],2)
        self.assertTrue(r["baseline_ok"]);self.assertEqual(r["unplaced"],["a","b"])
    def test_bad_baseline(self):
        r=plan([n("a","x")],{"api":2},["a"],1)
        self.assertFalse(r["baseline_ok"]);self.assertEqual(r["deficits"],{"api":1})
    def test_multi_service(self):
        nodes=[n("a","x",["api","db"]),n("b","y",["api"]),n("c","z",["db"])]
        r=plan(nodes,{"api":1,"db":1},["a","b","c"],2)
        self.assertEqual([w["targets"] for w in r["waves"]],[["a"],["b","c"]])
    def test_parallel(self):
        r=plan([n("a","x"),n("b","y"),n("c","z")],{"api":0},["a","b","c"],2)
        self.assertEqual(len(r["waves"]),2)
    def test_invariants(self):
        nodes=[n(str(i),str(i%3),["api","db"] if i%2 else ["api"]) for i in range(8)]
        r=plan(nodes,{"api":5,"db":2},[x["id"] for x in nodes],3)
        for w in r["waves"]:
            self.assertGreaterEqual(w["available_during_wave"]["api"],5)
            self.assertGreaterEqual(w["available_during_wave"]["db"],2)
            self.assertLessEqual(len(w["targets"]),3)
        self.assertEqual(len({x for w in r["waves"] for x in w["targets"]}),8)
    def test_invalid(self):
        for nodes,minimums,targets,p in (([n("a","x")],{"api":1},["bad"],1),([n("a","x")],{"db":1},[],1),([n("a","x",up=False)],{"api":0},["a"],1),([n("a","x")]*2,{"api":0},[],1),([],{"api":True},[],1),([],{"api":0},[],True)):
            with self.assertRaises(ValueError):plan(nodes,minimums,targets,p)
