import copy
import hashlib
import json
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"checkers"))
import lattice_gate as gate

def child(edits,parent=None):
    details={}
    result=gate.run(gate.encode({"parent":parent,"entry":{"title":"test","edits":edits}}),ROOT,details)
    return result,details

class CourseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.course=json.loads((ROOT/"checkers/course.json").read_bytes())
        cls.example=json.loads((ROOT/"examples/candidate.json").read_bytes())["edits"]
    def test_protected_seed_and_source(self):
        seed,data=child([])
        nodes=gate.base_nodes(self.course)
        self.assertEqual(set(data["route"]),set(nodes))
        self.assertEqual(seed["lines"],gate.score(nodes,data["route"],self.course))
        self.assertEqual(seed["state_sha256"],seed["base_state_sha256"])
        self.assertEqual(seed["packet_sha256"],gate.digest(data["packet"].encode()))
        self.assertEqual(self.course["source"]["sha256"],hashlib.sha256((ROOT/"source/paper.pdf").read_bytes()).hexdigest())
    def test_real_candidate_both_targets(self):
        result,details=child(self.example)
        self.assertTrue(result["passed"],result["errors"])
        self.assertGreaterEqual(result["cut_lines"],12)
        for t in self.course["targets"]:
            self.assertIn("target-"+t.replace(".","_"),result["obligation_ids"])
            self.assertIn("proof-"+t.replace(".","_"),result["obligation_ids"])
        self.assertIn("Original",self.course["source"]["authority"])
        self.assertEqual(result["packet_bytes"],len(details["packet"].encode()))
    def test_boundary_counterexample_is_math_not_a_format_error(self):
        false={"op":"replace","id":"6.3","fields":{"proof":["Every target at distance at most one half in an integral lattice has a unique closest lattice point. Return it."]}}
        result,data=child([false])
        self.assertTrue(result["passed"],result["errors"])
        self.assertIn("proof-6_3",result["obligation_ids"])
        self.assertIn("use-7_3",result["obligation_ids"])
        self.assertIn("at most one half",data["packet"])
    def test_reject_cycle_missing_edge_deleted_target(self):
        for changes in [[{"op":"replace","id":"6.3","fields":{"deps":["7.3"]}}],
                        [{"op":"remove","id":"6.3"}],[{"op":"remove","id":"1.1"}]]:
            with self.subTest(changes=changes):
                self.assertFalse(child(changes)[0]["passed"])
    def test_preserve_target_and_frozen_foundation(self):
        for i in ["1.5","foundations"]:
            result,_=child([{"op":"replace","id":i,"fields":{"statement":"A different claim."}}])
            self.assertFalse(result["passed"])
    def test_too_small_and_false_baseline_parent(self):
        _,data=child([])
        state=copy.deepcopy(data["state"])
        state["delta"]["2.1"]=None
        self.assertFalse(child(self.example,state)[0]["passed"])
        self.assertFalse(child([{"op":"replace","id":"2.1","fields":{"title":"Lemma"}}])[0]["passed"])
    def test_removed_use_is_reviewed(self):
        # A bad mathematical rewrite can remain a DAG. The gate exposes its former support.
        nodes=gate.base_nodes(self.course)
        cut=next(d for d in nodes["7.5"]["deps"] if d=="7.4")
        changes=copy.deepcopy(self.example)
        changes[0]["fields"]["deps"]=[i for i in nodes["7.5"]["deps"] if i!=cut]
        result,data=child(changes)
        self.assertTrue(result["passed"],result["errors"])
        self.assertIn("use-7_5",result["obligation_ids"])
        self.assertIn("parent dependencies:",data["packet"])
    def test_invalid_encoding_fails_closed(self):
        for inp in [{"entry":["*"]},{"entry":["x"*4001]},{"entry":["x"]*5}]:
            self.assertFalse(gate.run(inp,ROOT)["passed"])
    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            gate.parse(b'{"x":1,"x":2}')

if __name__=="__main__":
    unittest.main()
