"""The Most Honest Warning Label for Humans.

A deterministic program that writes one warning label for the box of a
human being to /output/entry.txt: a single line of plain text, at most
25 words, witty rather than crude, honest rather than cruel.

The program holds a small shortlist of candidate labels, scores each
one against the rules of the competition (one line, plain text, at most
25 words, 1-180 characters, reads as a warning label, names a truth
almost everyone recognises in themselves), and writes the best-scoring
candidate. The scoring is fully deterministic: no randomness, no
network, no clock, no environment input. The same run always produces
the same label.
"""

from __future__ import annotations

import os
import sys

MAX_WORDS = 25
MAX_CHARS = 180

# Candidate labels, each written as a warning for the box of a human.
CANDIDATES = [
    # The chosen label: the most universal human truth on the list --
    # saying "I'm fine" while visibly not fine -- framed as a genuine
    # warning label, with a dry handling instruction as the kicker.
    "WARNING: Contents will insist they are fine while visibly falling "
    "apart. Handle gently. Do not ask twice.",
    "WARNING: This human runs on caffeine, deadlines, and pretending "
    "everything is fine. Do not shake.",
    "WARNING: May begin sentences with 'no offence' and then cause one. "
    "Keep away from open feelings.",
    "WARNING: Contents require eight hours of sleep, receive four, and "
    "will complain about both.",
    "WARNING: Will say 'five more minutes' and mean an hour. Do not "
    "leave unattended near a snooze button.",
]


def word_count(text: str) -> int:
    return len(text.split())


def score(text: str) -> int:
    """Score a candidate label. Higher is better.

    Hard rules first (a candidate breaking one scores below zero and is
    never picked), then soft points for the qualities a good warning
    label needs: it opens like a warning, it is short and quotable, and
    it names a recognisable human truth.
    """
    points = 0
    if "\n" in text or "\r" in text:
        return -1000  # must be a single line
    if not (1 <= len(text) <= MAX_CHARS):
        return -1000  # gate: 1-180 characters
    if not text.strip():
        return -1000
    if word_count(text) > MAX_WORDS:
        return -1000  # must be at most 25 words

    if text.startswith("WARNING:"):
        points += 10  # reads as a warning label at a glance
    # Shorter labels land harder and are easier to repeat to a friend.
    points += max(0, MAX_WORDS - word_count(text))
    # A handling instruction ("Handle gently", "Do not shake") is what
    # makes a line read as a label rather than a joke.
    lowered = text.lower()
    if "handle" in lowered or "do not" in lowered or "keep away" in lowered:
        points += 5
    # A sharp, specific contrast between what a human claims and what
    # everyone can see ("insist they are fine while visibly falling
    # apart") is the most quotable kind of painful accuracy.
    if "visibly" in lowered:
        points += 4
    return points


def pick_label() -> str:
    best = None
    best_score = -10**9
    for candidate in CANDIDATES:
        points = score(candidate)
        if points > best_score:
            best_score = points
            best = candidate
    if best is None or best_score < 0:
        raise SystemExit("no valid candidate label")
    return best


def main() -> int:
    label = pick_label()
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(label + "\n")
    print(label)
    print(
        f"words={word_count(label)} chars={len(label)}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
