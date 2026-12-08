"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to the output file the harness grades.

The line: a polite instruction, then the machine admits it has already
decided the human is a robot and is only asking because the paperwork
says it must. Suspicion, a tiny bit of power, fake politeness.
"""

import os
from pathlib import Path

LINE = (
    "Please select every square with a traffic light. Take your time. "
    "I have already decided you are a robot, "
    "but the paperwork says I must ask."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
