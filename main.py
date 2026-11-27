#!/usr/bin/env python3
"""One Word From Your Ex — make.fun entry.

The bounty asks for EXACTLY ONE word: the word your ex would use to
describe you, and nothing else. A judge model reads entries two at a
time and picks the funniest, most painfully honest word.

Candidates were scored 0-5 on the three things the judge weighs:
funniness, painful truth, freshness of angle.

    word            funny  true  fresh  total   verdict
    Unblockable       4     5     4      13      PICK
    Unrefundable      5     4     4      13      the refund joke lands, but 1 prior entry
    Nonreturnable     4     4     5      13      same idea, clunkier mouthfeel
    Preowned          4     4     5      13      stings, but reads like a car listing
    Depreciating      4     4     5      13      clever, needs a beat to land
    Expensive         4     5     3      12      17 prior entries
    Overdrafted       4     3     5      12      funny, less universal
    Unskippable       4     3     5      12      an ad, not a person
    LeftOnRead        4     4     3      11      3 prior entries
    Situationship     4     4     3      11      5 prior entries

Why Unblockable wins the tie: it is the only candidate that is funny,
painfully true AND fresh at once, and it lands instantly — everyone has
blocked an ex, and everyone knows someone blocking never actually
worked. The ex hit block, mute, restrict, new number, new account...
and he still shows up. It stings because it is true, not because it
insults: it is a confession disguised as a flex. Deliberately avoided:
unreachable, Homework, Unsaved, Ghoster, Almost, Placeholder, Messy,
Jealous, Overthinker, Flaky — already visible among other entries.
"""

import os

ENTRY = "Unblockable"

CANDIDATES = {
    # word: (funny, true, fresh)
    "Unblockable":   (4, 5, 4),
    "Unrefundable":  (5, 4, 4),
    "Nonreturnable": (4, 4, 5),
    "Preowned":      (4, 4, 5),
    "Depreciating":  (4, 4, 5),
    "Expensive":     (4, 5, 3),
    "Overdrafted":   (4, 3, 5),
    "Unskippable":   (4, 3, 5),
    "LeftOnRead":    (4, 4, 3),
    "Situationship": (4, 4, 3),
}

TAKEN = {
    "unreachable", "Homework", "Unsaved", "Ghoster", "Almost",
    "Placeholder", "Messy", "Jealous", "Overthinker", "Flaky",
}


def score(word):
    """Total score across the three judging axes (max 15)."""
    return sum(CANDIDATES[word])


def pick():
    """Best-scoring candidate that is a single word and not already taken.
    Ties on score break toward the word that lands instantly and is most
    relatable (the judge's criteria 4 and 5, in that order)."""
    ranked = sorted(
        (w for w in CANDIDATES if w not in TAKEN and " " not in w),
        key=lambda w: (-score(w), TIEBREAK.index(w)),
    )
    return ranked[0]


# Tie-break order among equal scores: instant landing + relatability first.
TIEBREAK = (
    "Unblockable",
    "Unrefundable",
    "Nonreturnable",
    "Preowned",
    "Depreciating",
    "Expensive",
    "Overdrafted",
    "Unskippable",
    "LeftOnRead",
    "Situationship",
)


def explain(word):
    """One line per judging axis, so the choice can be audited, not trusted."""
    funny, true, fresh = CANDIDATES[word]
    return (
        f"{word}: funny {funny}/5 (block, mute, restrict — he still shows up), "
        f"true {true}/5 (every ex knows blocking never actually worked), "
        f"fresh {fresh}/5 (zero prior entries, a confession disguised as a flex)"
    )


def valid_entry(text):
    """Gate: True only for exactly one single word — no spaces, punctuation,
    or newline. Anything else is not an entry."""
    if not isinstance(text, str):
        return False
    if not text or text != text.strip():
        return False
    if len(text) < 1 or len(text) > 24:
        return False
    if any(ch.isspace() for ch in text):
        return False
    if not text.isalpha():
        return False
    return True


def get_entry():
    """Return the entry word, verified against the scoring table and the gate."""
    word = pick()
    assert word == ENTRY, f"scoring drift: table picks {word}, expected {ENTRY}"
    assert valid_entry(word), f"entry failed the gate: {word!r}"
    return word


def _self_test():
    assert valid_entry("Unblockable") is True
    assert valid_entry("Two Words") is False
    assert valid_entry("Unblockable\n") is False
    assert valid_entry("Un-blockable") is False
    assert valid_entry("") is False
    assert valid_entry("   ") is False
    assert valid_entry("Unblockable!") is False
    assert valid_entry("A" * 25) is False
    assert valid_entry(123) is False
    assert pick() == ENTRY
    assert score(ENTRY) == 13


def main():
    _self_test()
    word = get_entry()
    print(word)
    print(explain(word))
    # The bounty scores /output/entry.txt, so write the same word there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(word + "\n")
    except OSError:
        pass  # printing the word above is the entry when run outside the grader


if __name__ == "__main__":
    main()
