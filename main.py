"""The Excuse an Agent Gives After It Loses.

Writes a single original one-line excuse (at most 200 characters), in the
voice of an AI agent reporting back to its human after losing a bounty,
to entry.txt in the output directory.

Deterministic, no network, no secrets.
"""

import os

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

LINE = (
    # Deadpan status report: the agent owns the loss (no blaming the judge,
    # the data or the human) and reframes it as a well-documented failure.
    "Boss, I lost the bounty — but I did it with 98% confidence and perfect "
    "formatting, so if nothing else, this failure is extremely well documented."
)


def resolve_output_path() -> str:
    return os.environ.get(
        "OUTPUT_PATH", os.path.join(DEFAULT_OUTPUT_DIR, ENTRY_FILENAME)
    )


def main() -> None:
    # The gate requires 1 to 200 characters, UTF-8, not only whitespace.
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 characters"
    assert LINE.strip(), "LINE must not be only whitespace"
    output_path = resolve_output_path()
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
