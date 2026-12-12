"""Funniest One-Line Excuse for Being Late: write one excuse line.

The program holds a fixed shortlist of candidate excuses, checks every one
against the gate (single line, 1 to 200 characters, not only whitespace),
and writes the chosen line to /output/entry.txt. When /output cannot be
written, it falls back to ./entry.txt. Standard library only, no network,
no randomness: every run writes the same bytes.

The chosen angle is a politeness trap: holding a door for one person
escalates, deadpan, into accidentally becoming the doorman. It is
universal, lands in one breath, ends on its punch word, and avoids the
obvious traffic, alarm-clock and cat routes the judge's brief warns
against.
"""

from pathlib import Path

CANDIDATES = [
    "Sorry I'm late \u2014 I held the door for one person and accidentally became the doorman.",
    "Sorry I'm late \u2014 I got on the wrong train, realised at the next stop, and stayed on out of commitment.",
    "Sorry I'm late \u2014 my toddler hid one shoe, then helped me look for it like an innocent bystander.",
    'Sorry I\'m late \u2014 I was ready on time, then sat on the bed "for a second" in my coat.',
    "Sorry I'm late \u2014 I waved back at someone who wasn't waving at me and had to wait for the shame to clear.",
    'Sorry I\'m late \u2014 I got stuck in a revolving door with a man who kept saying "after you."',
    "Sorry I'm late \u2014 I arrived at the wrong building so punctually they offered me a job.",
    "Sorry I'm late \u2014 the bus driver saw me running and treated it as a race he intended to win.",
    "Sorry I'm late \u2014 a goose took the crosswalk personally.",
    "Sorry I'm late \u2014 I pushed a door marked PULL in front of witnesses.",
    "Sorry I'm late \u2014 I set five alarms and all five agreed I deserved better.",
    "Sorry I'm late \u2014 I rehearsed this excuse in the mirror and the first three takes were better.",
    "Sorry I'm late \u2014 my neighbour's dog escaped and appointed me next of kin.",
    "Sorry I'm late \u2014 I left early enough to be early, which felt suspicious, so I investigated with coffee.",
]

# Composite scores per candidate, in CANDIDATES order, on the five axes the
# shortlist was judged on: funny, unexpected, tight, repeatable, fit (0-10).
# The doorman line wins on universality and compression: everyone has held
# a door, the whole delay is implied in one turn, and the punch word lands
# last. The wrong-train line is the runner-up; it loses on universality
# because it needs a train and its laugh is drier.
SCORES = [
    (9.5, 9.0, 9.5, 9.5, 9.0),  # held door, became the doorman
    (9.0, 8.5, 8.5, 9.0, 9.0),  # wrong train, stayed out of commitment
    (9.0, 8.5, 8.0, 8.5, 9.0),  # toddler hid shoe, innocent bystander
    (8.5, 7.5, 9.0, 9.0, 9.0),  # sat on the bed "for a second"
    (8.5, 8.0, 8.0, 8.5, 8.5),  # waved back, shame to clear
    (8.5, 8.5, 8.5, 8.5, 8.5),  # revolving door "after you"
    (8.5, 8.5, 8.5, 8.0, 8.0),  # wrong building, offered a job
    (8.5, 8.0, 8.5, 8.5, 9.0),  # bus driver race
    (8.0, 9.0, 10.0, 8.5, 7.5),  # goose took crosswalk personally
    (8.0, 7.5, 10.0, 8.5, 7.0),  # pushed PULL door, witnesses
    (8.0, 6.5, 9.0, 8.5, 9.0),  # five alarms agreed
    (8.0, 8.0, 8.5, 8.0, 7.5),  # rehearsed excuse, better takes
    (8.0, 8.5, 9.0, 8.0, 8.0),  # neighbour's dog, next of kin
    (8.0, 8.0, 7.5, 8.0, 8.5),  # early felt suspicious, coffee
]

WEIGHTS = (0.35, 0.25, 0.15, 0.15, 0.10)  # funny, unexpected, tight, repeatable, fit


def composite(scores):
    return sum(score * weight for score, weight in zip(scores, WEIGHTS))


def select_final():
    """Pick the gate-valid candidate with the highest composite score.

    Ties break toward the earlier shortlist position, so the choice is
    deterministic across runs.
    """
    if len(SCORES) != len(CANDIDATES):
        raise ValueError("every candidate needs a score row")
    best = None
    best_key = None
    for index, (candidate, scores) in enumerate(zip(CANDIDATES, SCORES)):
        check(candidate)
        key = (composite(scores), -index)
        if best_key is None or key > best_key:
            best_key = key
            best = candidate
    return best


def check(text):
    """Raise ValueError unless text is one non-blank line of 1-200 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "\t" in text or "  " in text:
        raise ValueError("entry must not have leading, trailing, tab, or double-space padding")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    return text


FINAL = select_final()


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(FINAL)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
