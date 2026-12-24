"""Write the Wi-Fi router's excuse for dropping the call."""

from pathlib import Path

EXCUSE = (
    "You microwave fish at 2:47 every day straight through my 2.4GHz band, "
    "so your frozen call was not a drop. It was collateral."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
