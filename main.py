import os

ENTRY = """Midnight Kitchen - Black Opium-inspired, 25 g (about 30 ml), about 13% fragrance
Use perfume-grade, alcohol-soluble materials only if suppliers' skin-use limits permit these amounts. Weigh into a clean glass bottle (0.1 g kitchen scale):
0.8 g vanilla absolute
0.6 g coffee absolute
0.5 g patchouli essential oil
0.4 g jasmine absolute
0.4 g cedarwood essential oil
0.3 g orange blossom absolute
0.3 g skin-safe pear accord (10% in DPG)
0.2 g pink pepper CO2 extract
21.5 g perfumer's alcohol (190-proof ethanol)
Warm thick absolutes, closed, in hand-warm water 5 minutes. Add fragrance materials, swirl, then alcohol. Cap; shake 30 seconds. Macerate cool and dark 14 days, shaking daily the first week; cure 7 more days untouched. If cloudy, chill 24 hours and filter once through a paper coffee filter into a spray bottle.
Patch test: apply a little inside the elbow; wait 48 hours. Wash off and stop if redness or itching. Keep from eyes, broken skin, flames and children; never ingest.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
