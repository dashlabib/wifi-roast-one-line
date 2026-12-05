"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single merciless roast of the author's Wi-Fi to entry.txt
in the output directory. Pure Python stdlib, no network, no clock,
no randomness: the same bytes every run.
"""

import os

ENTRY = (
    "My Wi-Fi is so slow, the loading spinner retired mid-spin, "
    "my downloads opened a missing-persons case, and the buffering "
    "icon now buffers itself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
