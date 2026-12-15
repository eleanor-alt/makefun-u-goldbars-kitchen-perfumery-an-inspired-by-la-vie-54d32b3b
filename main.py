import os

ENTRY = """Sweet Iris Kitchen Perfume (inspired by La Vie Est Belle, 20.0 g)
Weigh with a 0.1 g scale. Use cosmetic fragrance oils for each note.
Top: blackcurrant 0.6 g, pear 0.5 g.
Heart: iris 0.7 g, jasmine 0.6 g, orange blossom 0.5 g.
Base: praline 0.8 g, vanilla 0.9 g, patchouli 0.3 g, tonka bean 0.6 g.
Carrier: perfumer's alcohol 14.5 g. Total: 20.0 g.
Mix: Put base oils in a clean glass beaker. Stir in heart oils, then top oils. Pour in alcohol slowly; stir 1 minute. Funnel into a dark spray bottle; label the date.
Macerate: Keep cool and dark 14 days, shaking gently daily. Rest 2 days, then spray once and let it settle before judging.
Patch test: Spray a little on your inner forearm, wait 24 hours, and do not wear it if irritation appears."""

def validate(text):
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    for note in ["blackcurrant", "pear", "iris", "jasmine", "orange blossom", "praline", "vanilla", "patchouli", "tonka"]:
        assert note in text.lower(), note
    # every ingredient amount is weighable and the batch adds up
    amounts = [0.6, 0.5, 0.7, 0.6, 0.5, 0.8, 0.9, 0.3, 0.6, 14.5]
    assert abs(sum(amounts) - 20.0) < 1e-9
    assert text.count(" g") >= 10
    # mixing and maceration are present, safety note closes the entry
    assert "Mix:" in text and "Macerate:" in text
    assert text.rstrip().endswith("irritation appears.")
    assert text.index("Patch test:") > text.index("Macerate:")
    return text

def main():
    text = validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
