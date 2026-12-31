import unittest, sys, pathlib, subprocess, json, csv, io
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from hook_lab import generate, score_hook, HINGLISH_TEMPLATES, TEMPLATES
class T(unittest.TestCase):
    def test_generate_count_and_ranked(self):
        h=generate("ancient humans",count=5); self.assertEqual(len(h),5); self.assertGreaterEqual(h[0][0],h[-1][0])
    def test_strong_beats_weak(self):
        self.assertGreater(score_hook("You scroll 7 hours. But what did ancient humans do?")[0],score_hook("This video is about history and some things happened in the past over a long period of time and stuff")[0])
    def test_score_json_output(self):
        out=subprocess.check_output([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"--score","You scroll 7 hours. But what did ancient humans do?","--json"],text=True)
        d=json.loads(out); self.assertGreater(d["score"],50); self.assertTrue(d["reasons"])
    def test_hinglish_templates(self):
        self.assertEqual(len(HINGLISH_TEMPLATES),5)
        h=generate("ancient humans",audience="students",count=5,language="hinglish")
        self.assertEqual(len(h),5)
        joined=" ".join(hook for _,hook in h)
        self.assertIn("koi nahi",joined); self.assertIn("galatfehmi",joined); self.assertIn("students",joined)
        english=" ".join(hook for _,hook in generate("ancient humans",count=len(TEMPLATES)))
        self.assertNotIn("koi nahi",english)
    def test_hinglish_default_count(self):
        out=subprocess.check_output([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"ancient humans","--language","hinglish"],text=True)
        self.assertEqual(len(out.strip().splitlines()),len(HINGLISH_TEMPLATES))
    def test_history_skips_used_hooks_for_same_topic(self):
        import tempfile
        script=str(pathlib.Path(__file__).parents[1]/"hook_lab.py")
        with tempfile.TemporaryDirectory() as d:
            hist=pathlib.Path(d)/"hooks-history.jsonl"
            first=json.loads(subprocess.check_output([sys.executable,script,"ancient humans","--count","3","--history",str(hist),"--json"],text=True))
            second_proc=subprocess.run([sys.executable,script,"ancient humans","--count","3","--history",str(hist),"--json"],capture_output=True,text=True,check=True)
            second=json.loads(second_proc.stdout)
            self.assertEqual(len(first),3); self.assertEqual(len(second),3)
            self.assertTrue({x["hook"] for x in first}.isdisjoint({x["hook"] for x in second}))
            self.assertIn("Skipped 3 hook(s)",second_proc.stderr)
    def test_history_topic_trailing_period_same_key(self):
        import tempfile
        script=str(pathlib.Path(__file__).parents[1]/"hook_lab.py")
        with tempfile.TemporaryDirectory() as d:
            hist=pathlib.Path(d)/"h.jsonl"
            first=json.loads(subprocess.check_output([sys.executable,script,"ancient humans","--count","3","--history",str(hist),"--json"],text=True))
            second=json.loads(subprocess.check_output([sys.executable,script,"ancient humans.","--count","3","--history",str(hist),"--json"],text=True))
            self.assertTrue({x["hook"] for x in first}.isdisjoint({x["hook"] for x in second}))
    def test_count_validated(self):
        r=subprocess.run([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"ancient humans","--count","-2"],capture_output=True,text=True)
        self.assertNotEqual(r.returncode,0); self.assertIn("--count must be",r.stderr)
    def test_csv_output_quotes_commas(self):
        out=subprocess.check_output([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"rice, wheat and salt","--count","3","--csv"],text=True)
        rows=list(csv.reader(io.StringIO(out)))
        self.assertEqual(rows[0],["score","hook"]); self.assertEqual(len(rows),4)
        self.assertTrue(all(r[0].isdigit() and "rice, wheat and salt" in r[1] for r in rows[1:]))
    def test_csv_score_and_format_conflict(self):
        out=subprocess.check_output([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"--score","You scroll 7 hours. But what did ancient humans do?","--csv"],text=True)
        rows=list(csv.reader(io.StringIO(out)))
        self.assertEqual(rows[0],["score","hook","reasons"]); self.assertGreater(int(rows[1][0]),50)
        r=subprocess.run([sys.executable,str(pathlib.Path(__file__).parents[1]/"hook_lab.py"),"ancient humans","--json","--csv"],capture_output=True,text=True)
        self.assertNotEqual(r.returncode,0); self.assertIn("cannot be combined",r.stderr)
if __name__=="__main__": unittest.main()
