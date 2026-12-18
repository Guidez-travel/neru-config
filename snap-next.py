#!/usr/bin/env python3
"""Cycle the cursor through clickable elements, nearest first.

Bound to "p" in Neru's [modes.mouse]. The first press jumps to the element
nearest the cursor. Each further press, while the cursor is still where the
last press left it, jumps to the next nearest one, measured from where the
cursor was before the first press. Moving the cursor any other way starts over.

With --back (bound to "Shift+P") it undoes the last jump, one step per press,
ending at the spot the cursor was on before the first press.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

NERU = shutil.which("neru") or "/usr/local/bin/neru"
STATE = os.path.join(tempfile.gettempdir(), "neru-snap-next.json")


def neru(*args):
    out = subprocess.run([NERU, *args], capture_output=True, text=True, timeout=5)
    if out.returncode != 0:
        sys.exit(out.stderr.strip() or "neru %s failed" % " ".join(args))
    return out.stdout


def cursor():
    c = json.loads(neru("query", "cursor", "--json"))
    return [c["x"], c["y"]]


def near(a, b, tolerance=2):
    return abs(a[0] - b[0]) <= tolerance and abs(a[1] - b[1]) <= tolerance


def main():
    back = "--back" in sys.argv[1:]
    here = cursor()
    try:
        with open(STATE) as f:
            state = json.load(f)
    except (OSError, ValueError):
        state = {}

    # path holds the elements visited since the anchor, in order.
    if state.get("landed") and near(here, state["landed"]):
        anchor, path = state["anchor"], state["path"]
    else:
        anchor, path = here, []

    if back:
        if not path:
            sys.exit("nowhere to go back to")
        path = path[:-1]
        target = path[-1] if path else anchor
    else:
        hints = json.loads(neru("query", "hints", "--capture-scope", "screen", "--json"))["hints"]
        centers = []
        for h in hints:
            c = [h["x"] + h["width"] // 2, h["y"] + h["height"] // 2]
            if not any(near(c, other) for other in centers):
                centers.append(c)
        if not centers:
            sys.exit("no clickable element found")
        centers.sort(key=lambda c: math.dist(c, anchor))

        def unvisited():
            return [c for c in centers if not near(c, here) and not any(near(c, v) for v in path)]

        candidates = unvisited()
        if not candidates:  # been to all of them: start the round again
            path = []
            candidates = unvisited()
        if not candidates:
            sys.exit("no other clickable element found")
        target = candidates[0]
        path = path + [target]

    neru("action", "move_mouse", "--x", str(target[0]), "--y", str(target[1]))
    with open(STATE, "w") as f:
        json.dump({"anchor": anchor, "landed": cursor(), "path": path}, f)


if __name__ == "__main__":
    main()
