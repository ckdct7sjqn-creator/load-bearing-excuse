"""Write the one-line load-bearing excuse to the output folder."""

import os

EXCUSE = "The 'temporary' retry wrapper is the only code that can talk to our payment provider; pull it and production goes down before anyone can answer the question in its comment: 'why does this work?'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
