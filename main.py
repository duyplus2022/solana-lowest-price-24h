import os
from pathlib import Path

LINE = "$57.85 — sellers sweep the $58.72 24h low and take out the $58 round number before bids reload."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
