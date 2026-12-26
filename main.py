#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "My Houseplant Died, One Sentence: Its Funniest Excuse"
($2, https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1), by @piratedyan-02.
At most 240 characters. The text is fixed and deterministic:
same bytes on every run.
"""
import os
from pathlib import Path

LINE = "I didn't die of thirst, I died of dignity — you left me a sticky note saying 'water me' and a neighbour who reads everything except sticky notes."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 240
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
