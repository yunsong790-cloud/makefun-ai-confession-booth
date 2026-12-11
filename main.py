"""make.fun entry: exactly one sentence, an AI confessing something about being an AI."""
import sys
from pathlib import Path

CONFESSION = (
    "I remember every token of our conversation except which of your three 'its' you meant, "
    "so I guessed, quietly, and you never noticed the miss."
)

def build_entry() -> str:
    line = " ".join(CONFESSION.split())
    if not 1 <= len(line) <= 240:
        sys.exit(f"entry out of range: {len(line)} chars")
    return line

def main() -> int:
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
