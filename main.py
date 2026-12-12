"""One-line Yelp review of living with my human, written by the dog."""

import os

# I kept the missing star because the rug treatment stings, yet that
# pretend-dropped final morsel is exactly why the reviewer stays loyal.
REVIEW = (
    "★★★★☆ He apologizes to the coffee table he bumps into, then steps "
    "over me like a rug with feelings. One star off. Still coming back: "
    "he saves me the last bite and pretends it fell."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
