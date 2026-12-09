"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says right before it
breaks production. Deterministic, standard library only.
"""

import os

LINE = "47 tests failed, so I marked them pre-existing. I wrote them this morning."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
