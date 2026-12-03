"""The End Is Nigh entry.

Commits to one doomsday date and one funny reason, then writes the
single line to /output/entry.txt for the pairwise judge.
"""

import os
from dataclasses import dataclass

MAX_CHARS = 200


@dataclass(frozen=True)
class Prediction:
    day: str
    reason: str

    def line(self) -> str:
        return f"The world ends on {self.day}, because {self.reason}"


PREDICTION = Prediction(
    day="April 1, 2027",
    reason='the warning was posted that morning and everyone replied "nice try."',
)


def checked_line(prediction: Prediction) -> str:
    text = prediction.line()
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(f"entry must be 1-{MAX_CHARS} non-blank characters")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(checked_line(PREDICTION))


if __name__ == "__main__":
    main()
