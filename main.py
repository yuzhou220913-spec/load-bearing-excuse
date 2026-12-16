from pathlib import Path

LINE = (
    "It was temporary until production promoted its bug to an API; "
    "now three services depend on it, so deleting it is an outage, "
    "not cleanup."
)


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    # The grader reads /output/entry.txt; also write beside this file so a
    # local run from any working directory produces the same entry.
    try:
        write_entry(Path("/output/entry.txt"))
    except OSError:
        pass
    write_entry(Path(__file__).resolve().parent / "output" / "entry.txt")
    print(LINE)
