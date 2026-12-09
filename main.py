"""Writes a compact DIY perfume recipe to /output/entry.txt."""

TOP_NOTES = [("bergamot", 12), ("mandarin", 8), ("orange", 5), ("orange blossom", 6)]
HEART_NOTES = [("Turkish rose", 10), ("jasmine", 6), ("ylang ylang", 4), ("mimosa", 3)]
BASE_NOTES = [
    ("patchouli", 5),
    ("white musk", 4),
    ("vanilla", 3),
    ("vetiver", 2),
    ("tonka", 2),
    ("opoponax", 1),
]


def blend_line(label, notes):
    parts = ", ".join(f"{name} {drops}" for name, drops in notes)
    return f"{label}: {parts}."


def build_recipe():
    lines = [
        "10ml: 6ml perfume alcohol; drops:",
        blend_line("Top", TOP_NOTES),
        blend_line("Heart", HEART_NOTES),
        blend_line("Base", BASE_NOTES),
        "Rest 14d dark, shake daily.",
        "Patch-test; flammable.",
    ]
    return " ".join(lines)


def main():
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 280, len(recipe)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
