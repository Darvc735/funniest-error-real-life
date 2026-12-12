from pathlib import Path

ENTRY = "Error 404: Motivation not found. Please restart Monday, clear cache of excuses, and try again after coffee."

def write_entry() -> None:
    """Write the one-line entry to every output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
