"""Check one clip's JSON plan before generation. See generation-failure-playbook.md."""
import argparse
import json
import math
import re
import sys
from pathlib import Path


def check(plan):
    if not isinstance(plan, dict):
        raise ValueError("expected a JSON object")
    prompt = plan["prompt"]
    duration = plan["seconds"]
    lines = plan["lines"]
    if not isinstance(prompt, str) or not prompt.strip() or not isinstance(lines, list):
        raise ValueError("provide a prompt and a lines array")
    if not positive(duration):
        raise ValueError("seconds must be positive")
    issues = []
    for field in ("approved_refs", "attachments", "opening", "previous_end"):
        state = plan[field]
        if not isinstance(state, dict) or any(
            not key.strip() or not isinstance(value, str) or not value.strip()
            for key, value in state.items()
        ):
            raise ValueError(f"{field} must map names to nonempty strings")

    if not isinstance(plan.get("beat"), str) or not plan["beat"].strip():
        issues.append("missing script beat")
    if not isinstance(plan.get("ending"), dict) or plan["opening"].keys() != plan["ending"].keys():
        issues.append("track the same items at opening and ending")
    visible = plan.get("visible")
    inventory = plan.get("image_contents")
    if not isinstance(visible, list) or not isinstance(inventory, dict):
        issues.append("missing shot visibility or image inventory")
    else:
        for tag, asset in plan["attachments"].items():
            if not tag.startswith("@Image"):
                continue
            facts = inventory.get(asset)
            if not isinstance(facts, list) or not facts:
                issues.append(f"{tag}: inspect {asset} before use")
                continue
            for fact in facts:
                if not isinstance(fact, str) or not fact.strip() or fact not in visible:
                    issues.append(f"{tag}: {asset} conflicts with shot: {fact}")

    refs = set(re.findall(r"@\w+", prompt))
    for tag in sorted(refs | plan["attachments"].keys() | plan["approved_refs"].keys()):
        if tag not in refs or tag not in plan["attachments"] or (
            plan["attachments"][tag] != plan["approved_refs"].get(tag)
        ):
            issues.append(f"{tag}: check prompt, approved asset and attachment")
    for key in sorted(plan["opening"].keys() | plan["previous_end"].keys()):
        if plan["opening"].get(key) != plan["previous_end"].get(key):
            issues.append(f"{key}: opening differs from incoming state")

    quotes = re.findall(r'"([^"]*)"', prompt.replace("“", '"').replace("”", '"'))
    if prompt.count('"') + prompt.count("“") + prompt.count("”") != 2 * len(quotes):
        issues.append("unmatched dialogue quote")
    if not lines and not re.search(r"\b(no one|nobody) speaks\b", prompt, re.I):
        issues.append("direct silence explicitly")
    total = 0
    for i, line in enumerate(lines, 1):
        if not isinstance(line, dict) or not positive(line.get("seconds")):
            raise ValueError(f"line {i}: supply positive speaking seconds")
        for field in ("speaker", "text"):
            if not isinstance(line.get(field), str) or not line[field].strip():
                raise ValueError(f"line {i}: supply {field}")
        if not re.search(r"(?<!\w)" + re.escape(line["speaker"]) + r"(?!\w)", prompt, re.I):
            issues.append(f"line {i}: speaker missing from prompt")
        if len(line["text"].split()) > 3 * line["seconds"]:
            issues.append(f"line {i}: over 3 words per second")
        total += line["seconds"]
    if total > duration + 1e-6:
        issues.append("speech exceeds clip duration")
    if quotes != [line["text"] for line in lines]:
        issues.append("quoted dialogue differs from approved lines or order")
    return issues


def positive(value):
    return type(value) in (int, float) and math.isfinite(value) and value > 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        issues = check(json.loads(args.plan.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, OverflowError) as error:
        parser.error(f"invalid clip plan: {error}")
    for issue in issues:
        print(issue)
    if not issues:
        print("Plan checks passed. Review staging and story by eye.")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
