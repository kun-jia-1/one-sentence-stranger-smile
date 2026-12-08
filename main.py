from pathlib import Path

# One sentence that makes a stranger smile.
# The entry is a single sentence of 177 characters: it names three
# small kindnesses, then turns them back on the reader.
# Keep the sentence exactly as given; the program writes it verbatim.
ENTRY = (
    "You're doing better than you think — the stranger who held the door, "
    "the friend you texted back, the plant you remembered to water: "
    "small kindnesses count, and today, so do you."
)

def main() -> None:
    text = ENTRY.strip()
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
