"""Check the Windows canvas contract at immutable revisions, without running plugin code."""
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
DRAWING = "Hopper.Grasshopper.CanvasShortcut.DrawingActive.v1"
KEY = "Hopper.Grasshopper.CanvasShortcut.KeyObserved.v1"
SHAPE = "96eaac68-5b6c-45a2-a21d-8d20720b58ed"
HOOK = "8cf774dcac97c4138a058d2103e4ea8cfeaceddd"
TRANSACTION = "tsoumdoa.hoppercode.active-transaction.v1"
LAYOUT_IDS = "HopperLayoutObjectIds"
FILES = {
    "HopperWire": {"SaveFollowUp.cs": [TRANSACTION]},
    "hoppercode": {"dotnet/Hopper.Grasshopper/BoundTransactionState.cs": [TRANSACTION]},
    "HopperDraw": {
        "Utilities/CanvasDrawingShortcut.cs": [DRAWING, KEY],
        "Shapes/NativeShapeObject.cs": [SHAPE],
    },
    "hopper-format": {
        "CanvasShortcutHook.Policy.cs": [DRAWING],
        "CanvasShortcutHook.cs": [KEY],
        "FormatApplier.cs": ["FormatUndoRecord", LAYOUT_IDS],
    },
    "hoppergroup": {
        "CanvasShortcutHook.Policy.cs": [DRAWING],
        "CanvasShortcutHook.cs": [KEY],
        "GroupMembershipManager.cs": [SHAPE, "HopperFormat.FormatUndoRecord", LAYOUT_IDS],
    },
    "better-gh-panel": {"src/BetterGhPanel/UI/PanelCanvasInput.cs": [DRAWING]},
    "dittohopper": {"src/DittoHopper.Grasshopper/CanvasPeers.cs": [DRAWING]},
}
REPOS = set(FILES) | {"m2d-plus", "conduit-plus"}


def pins(rows):
    result = {}
    for row in rows:
        name, sha = row["Repository"], row["Head"]
        if name not in REPOS or name in result or not re.fullmatch("[0-9a-f]{40}", sha):
            raise ValueError(f"Invalid or duplicate revision for {name}")
        if not re.fullmatch(rf"https://github\.com/tsoumdoa/{re.escape(name)}/pull/[1-9][0-9]*", row["PR"]):
            raise ValueError(f"Unexpected PR link for {name}")
        result[name] = sha
    if result.keys() != REPOS:
        raise ValueError(f"Missing revisions for {REPOS - result.keys()}")
    return result


def read(name, sha, path, local):
    if local:
        return subprocess.check_output(["git", "-C", str(local / name), "show", f"{sha}:{path}"])
    with urlopen(f"https://raw.githubusercontent.com/tsoumdoa/{name}/{sha}/{path}", timeout=30) as response:
        return response.read()


def check(name, path, data):
    for value in FILES[name][path]:
        if value.encode() not in data:
            raise ValueError(f"{name}/{path} is missing {value}")
    if path == "CanvasShortcutHook.cs":
        blob = b"blob %d\0" % len(data) + data
        if hashlib.sha1(blob, usedforsecurity=False).hexdigest() != HOOK:
            raise ValueError(f"{name}/{path} differs from the reviewed hook")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    args = parser.parse_args()
    with (ROOT / "candidates.csv").open(encoding="utf-8-sig", newline="") as stream:
        revisions = pins(csv.DictReader(stream))
    for repo, files in FILES.items():
        for filename in files:
            check(repo, filename, read(repo, revisions[repo], filename, args.local))
        print(f"OK {repo} at {revisions[repo][:8]}")
