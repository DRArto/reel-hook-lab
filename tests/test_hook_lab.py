import unittest, sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from hook_lab import generate, score_hook
class T(unittest.TestCase):
    def test_generate_count_and_ranked(self):
        h=generate("ancient humans",count=5); self.assertEqual(len(h),5); self.assertGreaterEqual(h[0][0],h[-1][0])
    def test_strong_beats_weak(self):
        self.assertGreater(score_hook("You scroll 7 hours. But what did ancient humans do?")[0],score_hook("This video is about history and some things happened in the past over a long period of time and stuff")[0])
if __name__=="__main__": unittest.main()
