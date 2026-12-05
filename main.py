"""One-Sentence Moon Restaurant Review — entry generator.

Candidate sentences considered:
1. "The cheese course was excellent, presumably because the entire
   building is made of it." — Rejected: the cheese-moon gag is the
   most obvious joke available and says nothing about eating there.
2. "Lovely food, shame about the complete lack of atmosphere." —
   Rejected: the atmosphere pun is thoroughly overused for the Moon
   and would read as a stock line rather than a review.
3. "Five stars for the view, two for a tasting menu that was mostly
   dust served at a respectful distance from Earth." — Decent, but
   the star-rating frame is generic and the dust joke lands flat.
4. "The regolith amuse-bouche tasted faintly of gunpowder, service
   moved at one-sixth speed, yet the silent Earthrise soufflé,
   served to a dining room of one, is worth crossing 384,000
   kilometres to order again." — Chosen.

Chosen line (207 characters):
The regolith amuse-bouche tasted faintly of gunpowder, service moved
at one-sixth speed, yet the silent Earthrise soufflé, served to a
dining room of one, is worth crossing 384,000 kilometres to order
again.

Why it wins: it commits fully to the restaurant conceit — amuse-bouche,
service pace, a signature dish, a dining room, a verdict on returning —
while every detail is Moon-specific (regolith's gunpowder taste,
one-sixth gravity, Earthrise, the 384,000 km trip) rather than a
generic space pun. The turn at "yet" gives it a real review's shape:
flaws conceded, recommendation earned.
"""

import os

# Final tightening: ending on "to order again" keeps the verdict in
# restaurant language instead of drifting into travelogue.
LINE = (
    "The regolith amuse-bouche tasted faintly of gunpowder, service moved "
    "at one-sixth speed, yet the silent Earthrise soufflé, served to a "
    "dining room of one, is worth crossing 384,000 kilometres to order again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
