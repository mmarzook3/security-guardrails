import subprocess
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


class DemoTests(unittest.TestCase):
    def test_demo_executes_and_preserves_original_fixture(self):
        fixture=ROOT/'tests/fixtures/tenant_store.py'
        before=fixture.read_bytes()
        result=subprocess.run([sys.executable,str(ROOT/'demos/run_demo.py')],capture_output=True,text=True,timeout=45)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(before,fixture.read_bytes())
        self.assertIn('4/4 tests passed',result.stdout)
        self.assertIn('BLOCKED:',result.stdout)
        self.assertNotIn('SYNTHETIC_DO_NOT_EXPORT',result.stdout+result.stderr)
        self.assertIn('not a live AI recording',result.stdout)
        transcript=ROOT/'demos/TRANSCRIPT.txt'
        if transcript.exists():self.assertEqual(result.stdout,transcript.read_text())

if __name__=='__main__':unittest.main()
