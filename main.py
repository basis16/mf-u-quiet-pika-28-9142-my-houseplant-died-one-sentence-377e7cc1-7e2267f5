"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

from pathlib import Path

# Drafted candidates were compared for plant voice, holiday context, and a
# single clean punchline; this neighbour/fake-plant version landed fastest.
ENTRY = (
    "While you were on holiday, your neighbour watered the fake plant twice "
    "and wished me luck, so I died out of respect for her confidence."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
