"""ETH Tomorrow: Sharpest Price Call Wins.

Reads the one-line call from call.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (the file the judge reads), printing it too.
No network, no secrets, deterministic output.
"""

import os
from pathlib import Path

CALL_FILE = Path(__file__).resolve().parent / "call.txt"


def main() -> None:
    call = CALL_FILE.read_text(encoding="utf-8").strip()
    if not call:
        raise SystemExit("call.txt is empty")
    if "\n" in call:
        raise SystemExit("call must be a single line")
    if len(call) > 240:
        raise SystemExit(f"call is {len(call)} chars, over the 240-char gate")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(call, encoding="utf-8")
    print(call)


if __name__ == "__main__":
    main()
