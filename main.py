"""Fridge light one-liner: cold meatloaf, a mumbled excuse, a blamed cat."""
import os

LINE = (
    "3 a.m.: I lit her eating cold meatloaf by hand, whispering "
    "'one bite won't count,' ready to blame the cat at breakfast "
    "\u2014 vegetarian since Tuesday, thumbless."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    for needed in ("cold meatloaf", "one bite", "cat at breakfast",
                   "vegetarian since Tuesday", "thumbless"):
        assert needed in LINE, needed
    assert LINE.endswith("thumbless.")  # twist stays the last word
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
