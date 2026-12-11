"""Write the one-line recipe entry to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

LINE = (
    "4 skin-on chicken thighs, 1 lemon, 6 garlic cloves: "
    "sear skin-down untouched 12 min, flip, add lemon + garlic "
    "\u2014 crackling skin, jammy garlic, glossy juices."
)


def main() -> None:
    # Gate: one UTF-8 line, at most 160 characters (this line is 156).
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
