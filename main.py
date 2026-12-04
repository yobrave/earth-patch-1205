#!/usr/bin/env python3
"""Builder for the Planet Earth v2.0 Patch Notes bounty on make.fun.

Turns entry.txt into the single changelog line the gate expects and
copies it to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import json
import os
from pathlib import Path

LIMIT = 180  # sealed scorer: 1..180 characters, not only white space


def clean(raw_text):
    """First non-blank line, CR and zero-width characters removed."""
    for bad in ("\r", "​"):
        raw_text = raw_text.replace(bad, "")
    candidates = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]
    return candidates[0] if candidates else ""


def main():
    root = Path(__file__).resolve().parent
    try:
        raw = (root / "entry.txt").read_text(encoding="utf-8")
    except OSError as err:
        print(json.dumps({"ok": False, "error": f"cannot read entry.txt: {err}"}))
        return 1
    line = clean(raw)
    receipt = {"ok": True, "chars": len(line), "limit": LIMIT}
    if not (1 <= len(line) <= LIMIT):
        receipt.update(ok=False, error=f"entry outside 1..{LIMIT} chars")
        print(json.dumps(receipt))
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)  # gate reader mounts /output here
    (out_dir / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
    print(json.dumps(receipt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
