import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from planner.service import Planner
ROOT=Path(__file__).resolve().parents[1]
class PlannerTests(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.path=Path(self.tmp.name)/"planner.json"; self.planner=Planner(self.path)
    def test_empty(self): self.assertEqual(self.planner.tasks(),[])
    def test_add_and_reload(self):
        task=self.planner.add(" Study ","2027-05-12"); self.assertEqual(task["title"],"Study"); self.assertEqual(Planner(self.path).tasks(),[task])
    def test_empty_title(self):
        with self.assertRaises(ValueError): self.planner.add("  ","2027-05-12")
        self.assertFalse(self.path.exists())
    def test_invalid_date(self):
        with self.assertRaises(ValueError): self.planner.add("Study","2027-02-30")
    def test_invalid_date_format(self):
        with self.assertRaises(ValueError): self.planner.add("Study","tomorrow")
    def test_order_by_date(self):
        self.planner.add("Later","2027-05-20"); self.planner.add("Earlier","2027-05-01"); self.assertEqual(self.planner.tasks()[0]["title"],"Earlier")
    def test_complete_only_selected(self):
        self.planner.add("One","2027-05-01"); self.planner.add("Two","2027-05-02"); self.planner.complete(2); self.assertEqual([t["completed"] for t in self.planner.tasks()],[False,True])
    def test_complete_unknown(self):
        with self.assertRaises(ValueError): self.planner.complete(999)
    def test_complete_idempotent(self):
        self.planner.add("One","2027-05-01"); self.planner.complete(1); self.planner.complete(1); self.assertTrue(self.planner.tasks()[0]["completed"])
    def test_delete(self):
        self.planner.add("One","2027-05-01"); self.planner.add("Two","2027-05-02"); self.planner.delete(1); self.assertEqual([t["id"] for t in self.planner.tasks()],[2])
    def test_no_identifier_reuse(self):
        self.planner.add("One","2027-05-01"); self.planner.delete(1); self.assertEqual(self.planner.add("Two","2027-05-02")["id"],2)
    def test_delete_unknown(self):
        with self.assertRaises(ValueError): self.planner.delete(4)
    def test_corrupt_json_preserved(self):
        self.path.write_text("broken JSON")
        with self.assertRaises(ValueError): self.planner.add("One","2027-05-01")
        self.assertEqual(self.path.read_text(),"broken JSON")
    def test_duplicate_ids_refused(self):
        sample=json.loads((ROOT/"examples/sample-data.json").read_text()); sample["tasks"][1]["id"]=1; self.path.write_text(json.dumps(sample))
        with self.assertRaises(ValueError): self.planner.tasks()
    def test_sample_data(self): self.assertEqual(len(Planner(ROOT/"examples/sample-data.json").tasks()),2)
    def test_cli_round_trip(self):
        for args in [["add","Prepare slides","--due","2027-05-10"],["complete","1"],["list"]]:
            r=subprocess.run([sys.executable,"-m","planner","--data",str(self.path),*args],cwd=ROOT,capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)
        self.assertIn("[x] Prepare slides",r.stdout)
if __name__=="__main__": unittest.main()
