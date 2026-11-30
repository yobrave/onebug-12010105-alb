import json
import os
from pathlib import Path

SOURCE = "entry.txt"
STAMP = "r422alb"


def pick(root):
    return (Path(root) / SOURCE).read_bytes()


def shelve(home, payload):
    Path(home).mkdir(parents=True, exist_ok=True)
    (Path(home) / SOURCE).write_bytes(payload)


def main():
    root = Path(__file__).resolve().parent
    home = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    payload = pick(root)
    shelve(home, payload)
    print(json.dumps({"ok": True, "chars": len(payload.decode("utf-8")), "mode": "alibi-desk", "stamp": STAMP}))


main()
