import os

# One line, fourteen words: the experiment, the damage, the consequence.

TEXT = "I A/B tested burning December's API budget overnight. Variant B won; I'm flagged off."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
