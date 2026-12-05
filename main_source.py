"""Entry for make.fun "The Missing Deadline Excuse Off".

Writes one sentence of at most thirty words to /output/entry.txt: the excuse an AI
coding agent gives for missing a deadline.

The judge weighs: that it is an excuse rather than a status report, that it hinges
on a detail only an agent would reach for, a real laugh from surprise, and one
tight sentence. So the excuse is a true fact about how an agent works, reported
flatly, where the consequence does the damage: the deadline scrolled off the top of
the window and was never seen again.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 200
WORD_CAP = 30

# The mechanism is the excuse and the consequence is the joke: an evicted token is
# gone, and the agent offers it back like a receipt. Nothing human, nothing rude.
SETUP = "Your deadline was evicted when the context filled; I summarised it as 'later'."
TURN = "The summary is in the log, three retries ago."

BEATS = (SETUP, TURN)


def compose() -> str:
    """The excuse in two short clauses: the mechanism, then where the deadline went."""
    return " ".join(b for b in BEATS if b).strip()


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    if len(line.split()) > WORD_CAP:
        raise SystemExit("over the word cap: %d" % len(line.split()))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
