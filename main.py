"""Sleep Eviction: one alarm-clock review, checked against the 140 cap."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 140


def load_review() -> str:
    review = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert review and "\n" not in review, "the review is a single line"
    assert len(review) <= MAX_CHARS, f"review over {MAX_CHARS} chars"
    assert "evicts" in review, "the eviction punchline stays in"
    assert "missed rent" in review, "the rent comparison stays in"
    return review


def run() -> None:
    review = load_review()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(review + "\n", encoding="utf-8")
    print(review)


if __name__ == "__main__":
    run()
