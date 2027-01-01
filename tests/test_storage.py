import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "core/bitebox-director/scripts/plan_uploads.py"


class StorageTests(unittest.TestCase):
    def test_reuse_and_reserve(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name, content in (("a", b"same"), ("b", b"new"), ("c", b"new")):
                (root / name).write_bytes(content)
            record = dict(projectId="p", mediaId="m", bytes=4,
                          sha256=hashlib.sha256(b"same").hexdigest())
            job = dict(projectId="p", verifiedMedia=[record], clips=dict(a="a", b="b", c="c"),
                       freeBytes=7, reviewReserveBytes=4)

            def run():
                f = root / "job.json"
                f.write_text(json.dumps(job))
                return subprocess.run([sys.executable, SCRIPT, f], capture_output=True, text=True)

            result = run()
            self.assertEqual(result.returncode, 0)
            plan = json.loads(result.stdout)
            self.assertEqual(plan["reuse"], {"a": "m"})
            self.assertEqual(plan["uploads"][0]["slots"], ["b", "c"])
            self.assertEqual(plan["uploadBytes"], 3)
            job["freeBytes"] = 6
            self.assertEqual(run().returncode, 1)
            record["projectId"] = "another"
            self.assertEqual(run().returncode, 2)
