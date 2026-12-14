"""Tiny invented holiday for today, built to the playbook craft.

One concrete scene inside 140 characters: a memorable holiday name, a
celebration doable today, a specific object and number (one note, 7 days,
a mint), and an end turn that lands the charm on the last few words.
Revision: name kept short enough to say aloud and remember tomorrow.
"""

import os
from pathlib import Path

LINE = (
    "National Pocket-Thank-You Day: leave one handwritten thanks in a coat "
    "pocket for Future You to find in 7 days — preferably with a mint."
)

CAP = 140
ANCHORS = ["Pocket-Thank-You Day", "one handwritten thanks", "7 days", "mint"]


def validate(text: str) -> None:
    assert len(text) <= CAP, f"length {len(text)} exceeds cap {CAP}"
    for anchor in ANCHORS:
        assert anchor in text, f"missing anchor: {anchor}"


def emit(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    validate(LINE)
    path = emit(LINE)
    print(f"{len(LINE)} chars -> {path}")
