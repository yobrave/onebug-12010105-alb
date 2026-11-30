import os
import sys
import json


def stage_alibi():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "entry.txt"), "r", encoding="utf-8") as fh:
        text = fh.read().strip()
    if len(text) == 0:
        sys.exit("nothing to stage")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    alibi_chars = len(text)
    return {"ok": True, "bytes": len(text.encode("utf-8")), "words": len(text.split()), "chars": alibi_chars}


print(json.dumps(stage_alibi()))
