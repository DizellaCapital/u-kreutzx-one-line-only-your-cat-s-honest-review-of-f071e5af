"""One Line Only: Your Cat's Honest Review of You (make.fun).

Writes one honest cat review (max 120 characters) to the output directory.
Stdlib only.
"""

import os

LINE = (
    "You bought a $90 bed. I sleep on your laptop. You close doors. "
    "I scream at 3am. One star. I kept you anyway."
)


def main() -> None:
    line = LINE
    # Strip nothing: the line is submitted exactly as written, spaces included.
    if not line:
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != line:
        raise ValueError("read-back mismatch: entry.txt does not match LINE")

    print(f"line length: {len(line)} characters")
    print(f"wrote: {out_path}")


if __name__ == "__main__":
    main()
