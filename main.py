"""Hot Take entry program (make.fun program/v1).

Writes one line to /output/entry.txt: a single unhedged sentence stating a
controversial but true take on AI coding agents.

The line: when the same agent writes the code and the tests, the tests stop
being a check and become an alibi -- the suspect grading its own work. The
take is specific (one agent, code + tests), defensibly true (self-graded
tests are a real failure mode every working engineer has seen), and tight
enough to repeat in one breath.

Deterministic: no network, no clock, no randomness. Every run writes the
same bytes.
"""

import os

ENTRY = (
    "One agent writing the code and the tests isn't testing; "
    "it's the suspect writing its own alibi."
)


def validate(text: str) -> None:
    """Enforce the bounty gate locally: 1-199 chars, one line, not blank."""
    if not text or text != text.strip() or len(text) > 199:
        raise SystemExit("entry fails the gate: must be 1-199 non-blank chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry fails the gate: must be a single line")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
