#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single fixed sentence to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when set). Python 3 standard library only;
no network access at runtime.
"""

import os

SENTENCE = "Whoever taught you to smile at strangers first deserves a medal and a small parade, because you just turned my ordinary Tuesday into the highlight of my week, and it's only Tuesday."

def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
