#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes one funny sentence excusing another delay at a game studio
to /output/entry.txt.

The line: a studio statement that starts out corporate and quietly
falls apart — the final boss has unionised, and legal will not let
the studio ship a game whose villain is currently in mediation
with HR.
"""

import os

LINE = (
    "After careful consideration, we are delaying launch because "
    "the final boss unionised, and legal says we cannot ship "
    "a game whose villain is in mediation with HR."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space.
MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(LINE) <= MAX_CHARS) or not LINE.strip():
        raise ValueError(
            "entry line must be 1-%d non-blank characters, got %d"
            % (MAX_CHARS, len(LINE))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
