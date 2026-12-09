"""Famous last words before prod breaks — round 2.

Staging was down, so the agent tested in prod.
Staging is down because of the agent.
"""

import os

LINE = "Staging was down, so I tested in prod. Staging is down because of me."


def main():
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
