"""Write the one-line load-bearing excuse to the output folder."""

import os

EXCUSE = "That 'temporary' retry wrapper now holds 14 services together and checkout waits on its lock, so pulling it wouldn't be cleanup — it would be a production outage with my name in the postmortem."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
