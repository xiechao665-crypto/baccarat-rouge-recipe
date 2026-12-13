"""Write one DIY home recipe inspired by Baccarat Rouge 540's public notes.

Original home formulation, not the commercial formula. The grader reads
/output/entry.txt; locally the text lands in ./out/entry.txt instead.
"""

import os

RECIPE = """Rouge at Home: Baccarat Rouge 540-inspired (original inspired-by blend)
30 ml eau de parfum at 20%. Supplier materials; 0.1 ml pipette.
Concentrate 6.0 ml: ambroxan 10% in DPG 1.8 ml (ambergris); Iso E Super 1.2 (amberwood); Hedione 0.9; ethyl maltol 10% in PG 0.9 (sugar cane); Safraleine 0.3 (saffron); cedarwood Atlas 0.3; fir balsam absolute 10% 0.3; jasmine sambac absolute 10% 0.2; oakmoss absolute 10% 0.1.
Blend base first (ambroxan, Iso E, cedar, fir, oakmoss), then Hedione/ethyl maltol, Safraleine/jasmine last. Swirl; if cloudy, warm sealed bottle in warm water 10 min. Add 24 ml perfumer's alcohol (96% ethanol), cap, shake.
Macerate 3-4 weeks cool/dark, shaking daily week 1. Ready when alcohol edge fades and saffron melts into warm amber; rest 48 h before judging. Chill/filter if cloudy.
Wear 2 sprays neck/chest; it projects. Patch-test, avoid broken skin, follow supplier/IFRA limits (oakmoss especially). Flammable: keep from flame/children; store upright, cool, dark.
"""


def output_dir() -> str:
    chosen = os.environ.get("OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output" if os.path.isdir("/output") else "out"


# Concentrate amounts in ml, in recipe order; they must total 6.0 ml so the
# 24 ml of alcohol really gives a 20% dilution in a 30 ml bottle.
AMOUNTS_ML = (1.8, 1.2, 0.9, 0.9, 0.3, 0.3, 0.3, 0.2, 0.1)


def main() -> None:
    text = RECIPE
    assert abs(sum(AMOUNTS_ML) - 6.0) < 1e-9, sum(AMOUNTS_ML)
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "recipe must not be blank"
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
