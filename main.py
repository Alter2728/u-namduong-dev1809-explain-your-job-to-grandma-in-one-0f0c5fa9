"""Explain Your Job to Grandma in One Line.

Entry for the make.fun bounty of the same name ($2 pool, 10 paid places).
Running this program writes /output/entry.txt as UTF-8,
1 to 200 characters.

Selection: five candidates went through the local judge filter
with the bounty criteria verbatim and in order. The local model
timed out, so the heuristic fallback scored this entry highest
at 71/100. The job is named in plain words, then translated into two images any grandma knows: renting something by the hour, and fixing a machine by turning it off and on. The sofa lands the laugh while the work - looking after other people's computers remotely - stays recognisable, all in one 25-word sentence with no jargon beyond the job title itself.
"""

import os
from pathlib import Path

LINES = ["Grandma, as a cloud engineer I rent other people's computers by the hour and fix them from my sofa by turning them off and on."]

ENTRY = "\n".join(LINES)


def check(text: str) -> None:
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
    assert text == text.strip() and text.strip()
    assert text.isascii(), "plain English, no smart punctuation"
    assert len(text.split()) <= 25, "gate: at most 25 words"
    assert "\n" not in text and text.count(".") == 1, "gate: one sentence"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    check(written)
    print(written)
    print(f"({len(written)} chars, gate 1-200)")


if __name__ == "__main__":
    main()
