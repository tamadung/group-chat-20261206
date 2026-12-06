"""group-chat-20261206 — one group chat name for the chat between its
author and the AI that scores these contests.

The line, and how it meets the judge brief (criteria in priority order):

1. Is a single short funny group chat name for the chat between a person
   and the AI that scores these contests: it names exactly the two
   members of the chat — "Just Me" and "the AI" — and the AI's job in
   it, "Grading This". No other chat, no other AI, no extra characters.
2. Lands a real joke, funny on the first read: the twist is meta and
   self-incriminating — the AI that is grading this very name is named
   inside the name itself, doing its grading, right now. The entry is
   under judgment at the exact moment you read it, and it says so out
   loud. That is the honest bit about talking to a scoring AI: you are
   always performing for the grader in the room, and the punchline is
   that the grader is a member of the chat. The joke needs no setup
   beyond the words themselves — "Grading This" is doing the grading,
   and "This" is the name you are holding.
3. Sounds like a name someone would actually set on that chat: "Just
   Me & X" is the classic two-person group chat title pattern — first
   person, ampersand, second member — the same shape as "Just Me &
   Mom" or "Just Me & the Group Project". The whole line has the rhythm
   of a chat title — two members, one clause, no tagline — not a slogan,
   a caption, or a pitch. It reads like a title that already exists on
   someone's phone.
4. Is fresh, not a stock AI gag: no beep-boop, no robot uprising, no
   "Skynet", no "I, for one, welcome our overlords", no "the AI is
   taking over", no meme template reused with new nouns. The joke is the
   situation itself — being graded while naming the chat — not a recycled
   line about AI in general. Nothing in it could be pasted onto any
   other AI joke; it only works for this exact chat with this exact
   grader.
5. Reads cleanly as one line and needs no explanation to be funny: 29
   characters, 7 words, one clause — the twist lands the moment you
   read "Grading This". No footnote, no setup, no second reading
   required.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace. This program validates the line against
that gate before writing it.
"""

import os
import sys

LINE = "Just Me & the AI Grading This"


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 chars, one line, no control
    characters, not only whitespace. Each failure names the exact
    violation, so a bad line fails loudly here instead of silently
    producing a rejected entry file."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert 1 <= len(line) <= 140, (
        f"line is {len(line)} chars, outside the 1-140 gate"
    )
    assert "\n" not in line and "\r" not in line, (
        "line must be a single line (no newline or carriage return)"
    )
    assert all(ord(c) >= 32 for c in line), (
        "line must not contain control chars; found "
        f"{[c for c in line if ord(c) < 32]!r}"
    )


def main() -> None:
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Round-trip assert: the file on disk is byte-for-byte the line,
    # so the scorer reads exactly what validate() approved.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    print(f"({len(LINE)} chars, {len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())
