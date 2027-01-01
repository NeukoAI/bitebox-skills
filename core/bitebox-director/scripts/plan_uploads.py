"""Read a project manifest and local files. Never upload or delete anything."""
import argparse
import hashlib
import json
from pathlib import Path


def plan(manifest, root):
    project = manifest["projectId"]
    if not isinstance(project, str) or not project.strip():
        raise ValueError("Missing projectId")
    known = {}
    for item in manifest["verifiedMedia"]:
        if item["projectId"] != project or not item["mediaId"]:
            raise ValueError("Expected a verified media ID from this project")
        known[item["sha256"], item["bytes"]] = item["mediaId"]
    uploads = []
    reuse = {}
    pending = {}
    for slot, filename in manifest["clips"].items():
        path = root / filename
        size = path.stat().st_size
        if not size:
            raise ValueError(f"Empty clip in {slot}")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        key = digest.hexdigest(), size
        if key in known:
            reuse[slot] = known[key]
        elif key in pending:
            pending[key]["slots"].append(slot)
        else:
            item = dict(slots=[slot], file=filename, sha256=key[0], bytes=size)
            pending[key] = item
            uploads.append(item)
    total = sum(x["bytes"] for x in uploads)
    reserve = manifest["reviewReserveBytes"]
    free = manifest["freeBytes"]
    if any(type(n) is not int or n < 0 for n in (free, reserve)):
        raise ValueError("Expected nonnegative integer byte counts")
    return dict(projectId=project, reuse=reuse, uploads=uploads, uploadBytes=total,
                reviewReserveBytes=reserve, shortfallBytes=max(0, total + reserve - free))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    path = parser.parse_args().manifest
    try:
        result = plan(json.loads(path.read_text(encoding="utf-8")), path.parent)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    raise SystemExit(1 if result["shortfallBytes"] else 0)
