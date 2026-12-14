"""Fridge light at 3 a.m., reporting exactly what it saw.

The entry is one fixed line for the fridge-light bounty: the light
catches a man eating the last spanakopita triangle while whispering
his excuse to himself, and he plans to blame the parrot at breakfast.
The turn is that the parrot, the household's one reliable witness,
has memorised the whisper and now repeats it too. This program
stores that line, checks it against the gate (one clean line, 1 to
160 characters), and writes it to the output file the grader reads.
Set ENTRY_OUTPUT to redirect the destination during local tests; the
text itself never changes, so every run emits identical bytes.
"""

import os

ENTRY = (
    "3 a.m.: I lit him eating the last spanakopita triangle, "
    "whispering 'crispy corner goes soggy'; he'll blame the parrot "
    "at breakfast — now it whispers it too."
)

LIMIT = 160


def validate(text):
    """Refuse anything that is not one clean line inside the gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("length outside the 1-160 gate: %d" % len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single trimmed line")
    if "spanakopita triangle" not in text:
        raise ValueError("the concrete leftover went missing")
    if "crispy corner goes soggy" not in text:
        raise ValueError("the whispered excuse went missing")
    if "blame the parrot at breakfast" not in text:
        raise ValueError("the breakfast blame went missing")
    if not text.endswith("now it whispers it too."):
        raise ValueError("the parrot's closing whisper went missing")


def emit():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit()
