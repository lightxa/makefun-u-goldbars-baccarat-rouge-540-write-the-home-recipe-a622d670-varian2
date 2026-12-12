import os

ENTRY = """Crystal Amber 540 (original inspired-by, 30ml)
From a perfumery supplier buy pre-dilutions; syringe into glass (ml):
Iso E Super 1.80 (amberwood), Hedione 1.20, ambroxan 10% 0.90, ethyl maltol 10% in DPG 0.60 (sugar cane), jasmine sambac absolute 10% 0.30, Atlas cedar 0.20, fir balsam 50% 0.15, safranal 1% 0.15, atranol-free oakmoss 10% 0.10. Total 5.40ml.
Add in that order, safranal last, so saffron sparks over jasmine, amberwood and balsam, never shouts. Swirl 1 minute.
"""

ENTRY += """Add 24.60ml 96% perfumer's ethanol (30ml, 18% blend), funnel into an amber spray, shake 20s. Macerate cool/dark 14-21 days, shake daily week 1; blotter-test days 7, 14, 21. Settled when alcohol bite fades and saffron-jasmine melts into sweet amber; if still sharp, wait another week. Filter only if hazy.
Wear 1-2 sprays on neck/chest, no rubbing. Patch-test 24h first (oakmoss ~0.03% final); avoid broken skin/eyes, stop if irritated, never ingest, keep from flame. Store upright, labelled/dated, away from heat/sun.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
