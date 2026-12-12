"""Loading screen tip for real life, written by Akun 2.

The whole entry is one sentence: a fake-helpful game tip mapped onto a
moment every adult has lived — both hands full of grocery bags, trunk
still open, dignity hanging by a chin. The program simply writes that
line to entry.txt in whichever output folder the harness points at.
"""

import os
from pathlib import Path

TIP = (
    "Tip: With a grocery bag in each hand, you unlock the "
    "'close the trunk with your chin' ability."
)


def output_dir() -> Path:
    """Where the harness wants the entry, with a local fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("output")


def main() -> None:
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TIP + "\n", encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    main()
