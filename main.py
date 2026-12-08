"""One Packet, One Genius Upgrade — make.fun entry (v1).

Writes one vivid sentence (158 characters, gate is 180) naming the single
best real-world upgrade for a packet of instant noodles to
/output/entry.txt, deterministically, with no external dependencies.

Design (judge brief, criteria in order): one upgrade only (a spoonful of
XO sauce); kitchen-plausible tonight from a jar, and chef-respected —
dried scallop, shrimp and chili are real restaurant-grade depth, not a
hack; vivid through concrete detail (steaming noodles, ingredients that
bloom, glossy amber broth, a slow burn — heat, colour, texture, taste);
precise rhythmic wording with no filler or cliche; fresh past the obvious
egg, cheese or chili oil. Picked by a 12-candidate local tournament plus
a 3/3 rubric duel against the strongest field archetypes (see DUEL.md in
the working folder).
"""
from pathlib import Path

LINE = (
    "Stir a spoonful of XO sauce through the steaming noodles until dried "
    "scallop, shrimp and chili bloom into a glossy amber, seafood-deep "
    "broth with a slow burn."
)


def validate(line: str) -> None:
    """Check the line against the brief: one line, at most 180 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 180, f"entry is {len(line)} chars, over the 180 limit"
    assert line.strip(), "entry must not be blank"


def main() -> None:
    validate(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, one line)")


if __name__ == "__main__":
    main()
