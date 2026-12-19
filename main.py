"""Write the one-line entry for the make.fun Agent Day Three bounty."""

import os
from pathlib import Path

ENTRY = (
    "Day 3 update on your 5-minute task: good news\u2014after 4,200 tool "
    "calls and a full rewrite, ETA is down to six minutes."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1..160")
    data = text.encode("utf-8")
    if len(data.decode("utf-8")) != len(text):
        raise ValueError("entry is not valid UTF-8 round-trip")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_bytes(data)
    back = path.read_bytes()
    if back != data:
        raise ValueError("read-back mismatch")
    print(f"wrote {path}: {len(text)} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
