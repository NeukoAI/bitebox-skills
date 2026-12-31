"""Compare approved clip lines with a plain UTF-8 transcript in spoken order."""
import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


def words(text):
    return re.findall(r"\w+(?:'\w+)*", text.casefold().replace("’", "'"))


def compare(lines, transcript):
    expected, labels = [], []
    if not isinstance(lines, list):
        raise ValueError("expected a lines array")
    for number, line in enumerate(lines, 1):
        tokens = words(line["text"])
        if not tokens or not line["speaker"].strip():
            raise ValueError(f"invalid line {number}")
        expected.extend(tokens)
        labels.extend([f'line {number} ({line["speaker"]})'] * len(tokens))
    actual = words(transcript)
    for action, i, j, a, b in SequenceMatcher(None, expected, actual, autojunk=False).get_opcodes():
        if action == "equal":
            continue
        location = ", ".join(dict.fromkeys(labels[i:j] or labels[i:i+1] or labels[-1:]))
        if action == "insert":
            action = "repeat" if a >= b-a and actual[a-(b-a):a] == actual[a:b] else "extra"
        elif action == "delete":
            action = "missing"
        else:
            action = "substitution"
        yield (f'{location or "silent clip"}, transcript word {a+1}: {action}, '
               f'expected {" ".join(expected[i:j])!r}, heard {" ".join(actual[a:b])!r}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("transcript", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        issues = list(compare(plan["lines"], args.transcript.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(f"invalid plan or transcript: {error}")
    for issue in issues:
        print(issue)
    if not issues:
        print("Words match. Verify voices and speakers by ear.")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
