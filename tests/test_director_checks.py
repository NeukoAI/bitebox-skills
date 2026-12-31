import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "core" / "bitebox-director"


class DirectorChecks(unittest.TestCase):
    def setUp(self):
        guide = (ROOT / "references/generation-failure-playbook.md").read_text(encoding="utf-8")
        self.plan = json.loads(guide.split("```json")[1].split("```")[0])

    def check(self, code, message, transcript=None):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "clip.json").write_text(json.dumps(self.plan), encoding="utf-8")
            command = [sys.executable, str(ROOT / "scripts/check_prompt.py"), "clip.json"]
            if transcript is not None:
                (folder / "take.txt").write_text(transcript, encoding="utf-8")
                command[1] = str(ROOT / "scripts/check_dialogue.py")
                command.append("take.txt")
            result = subprocess.run(command, cwd=folder, capture_output=True, text=True)
            output = result.stdout + result.stderr
            self.assertEqual(result.returncode, code, output)
            self.assertIn(message, output)

    def test_playbook(self):
        self.check(0, "passed")
        self.check(0, "match", "KEEP it safe!")

    def test_mismatches(self):
        self.plan["opening"]["key"] = "doorman right hand"
        self.plan["attachments"]["@Image1"] = "door-v1"
        self.plan["lines"][0].update(seconds=0.5, speaker="Eva", text="Hide it now.")
        for message in ("key:", "@Image1", "over 3", "speaker missing", "quoted dialogue"):
            self.check(1, message)

    def test_silence(self):
        self.plan.update(lines=[], prompt="Mara waits.", attachments={}, approved_refs={})
        self.check(1, "silence")
        self.plan["prompt"] += " No one speaks."
        self.check(0, "passed")
        self.check(0, "match", "")
        self.check(1, "extra", "Hi")

    def test_word_errors(self):
        for heard, flag in [("Keep it", "missing"), ("Keep it it safe", "repeat"),
                            ("Keep it safe please", "extra"), ("Keep it secret", "substitution")]:
            self.check(1, flag, heard)
        self.plan["lines"][0]["text"] = "Do not open it."
        self.check(1, "missing", "do open it")

    def test_invalid(self):
        self.plan["lines"][0]["seconds"] = 0
        self.check(2, "positive")
        self.plan = {}
        self.check(2, "invalid")
        self.check(2, "invalid", "")

    def test_approved_image_wrong_beat(self):
        self.plan["image_contents"]["door-v1"].append("second key in doorman hand")
        self.check(1, "conflicts with shot")

    def test_uninspected(self):
        del self.plan["image_contents"]["mara-v2"]
        self.check(1, "inspect mara-v2")

    def test_missing_ending(self):
        del self.plan["ending"]["key"]
        self.check(1, "track the same items")


if __name__ == "__main__":
    unittest.main()
