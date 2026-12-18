"""Write the entry text: explain a modern job to grandma in one line.

The job (training AI chatbots) is translated into grandma's own
world: correcting a robot's manners, all day, every day. The laugh
lands on a comparison she knows by heart -- her rude nephew --
while the work (teaching a chatbot to behave) stays recognisable.
"""

import os

LINE = (
    "Grandma, I train AI chatbots: I correct a robot's manners all day "
    "so it stops sounding like your rude nephew."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
