import subprocess,sys,unittest
from pathlib import Path
class T(unittest.TestCase):
    def test_selftest(self):
        r=subprocess.run([sys.executable,str(Path(__file__).parent.parent/"165-753-palika-citizen-service-brain.py"),"--selftest"],capture_output=True,text=True,timeout=60)
        self.assertEqual(r.returncode,0,r.stderr); self.assertIn("PASS",r.stdout)
if __name__=="__main__": unittest.main()
