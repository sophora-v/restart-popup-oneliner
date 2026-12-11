"""Write the honest 'Restart Required to Update' popup line to entry.txt.

Standard library only. The line goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt
when the variable is unset.
"""

import os
from pathlib import Path

LINE = """Restart required to install updates. Your unsaved essay — 3 hours of work, due in 20 minutes — will now be deleted with love. Restarting in 10… 9…"""


def main() -> None:
    text = LINE
    encoded = text.encode("utf-8")  # raises if the text is not valid UTF-8
    assert 1 <= len(text) <= 199, (
        f"line is {len(text)} characters, must be 1-199"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)
    assert output_path.read_bytes() == encoded, "round-trip mismatch"
    print(f"wrote {output_path}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(encoded)}")


if __name__ == "__main__":
    main()
