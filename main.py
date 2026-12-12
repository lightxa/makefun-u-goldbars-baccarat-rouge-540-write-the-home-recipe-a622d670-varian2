"""Home perfume recipe entry writer.

Builds a short, makeable spray formula inspired by a saffron,
jasmine, amberwood and cedar profile, then writes it as UTF-8
text to the harness output path.
"""

from pathlib import Path


TITLE = "Ruby Saffron Veil"
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000


def recipe_lines():
    """Return the recipe as individual lines, title first."""
    lines = []
    lines.append(TITLE)
    lines.append("Makes one 30 ml spray at about 18% perfume strength.")
    lines.append("Measure every liquid by syringe, in ml:")
    lines.append("24.60 ethanol 96% (perfumer's alcohol)")
    lines.append("1.50 Hedione; 1.40 Iso E Super (amberwood effect)")
    lines.append("0.70 cedarwood Atlas oil; 0.60 ethyl maltol 10% in ethanol")
    lines.append("0.50 jasmine absolute 10% in ethanol")
    lines.append("0.40 ambroxan 10% in ethanol; 0.10 fir balsam absolute 10%")
    lines.append("0.20 safranal 1% in ethanol (the saffron sparkle)")
    return lines


def method_lines():
    """Return mixing, maceration and safety lines."""
    steps = [
        "Method: pour ethanol into a clean glass bottle. Add Hedione, Iso E",
        "Super, cedar, ethyl maltol, jasmine, ambroxan, then fir balsam.",
        "Add safranal last, cap, and shake gently for one minute.",
        "Rest dark and cool 14 to 21 days, shaking daily the first week.",
        "Blotter test on days 3, 7, 14 and 21; spray only when the sweet",
        "amber, jasmine and dry cedar smell smooth, with no harsh edge.",
        "Safety: flammable; keep from flame, eyes and children. Do not ingest.",
        "Patch test inside the elbow for 24 hours; stop if irritation occurs.",
        "Check each supplier SDS and IFRA skin limit before wearing.",
    ]
    return steps


def build_entry():
    """Join all recipe lines into the final entry text."""
    all_lines = recipe_lines() + method_lines()
    text = "\n".join(all_lines)
    return text


def validate(text):
    """Check the entry fits the allowed character range."""
    length = len(text)
    if length < MIN_CHARS:
        raise ValueError("entry is empty")
    if length > MAX_CHARS:
        raise ValueError("entry exceeds 1000 characters")
    return length


def main():
    """Write the validated entry to the output file."""
    entry = build_entry()
    validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
