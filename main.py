"""The bus explains itself, in one sentence."""

import os

EXCUSE = (
    "I saw you, honestly, but the man in seat 4 had just unwrapped a tuna "
    "sandwich, my windows don't open, and I needed three more stops of "
    "headwind before I could bear to open my doors again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
