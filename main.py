"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single excuse line to /output/entry.txt for the judge.
"""

import os

EXCUSE = (
    "I left early, but my GPS rerouted me through a wedding, the "
    "photographer waved me into the family photo, and leaving before "
    "the cake felt illegal."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    targets = {"/output"}
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.add(env_dir)
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(
                os.path.join(directory, "entry.txt"), "w", encoding="utf-8"
            ) as fh:
                fh.write(EXCUSE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
