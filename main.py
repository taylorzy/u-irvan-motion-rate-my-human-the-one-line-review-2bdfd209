import argparse
from pathlib import Path


REVIEW = (
    "Two stars. He asked me to anonymize the staff survey. "
    "I removed the names. He sorted the complaints by who uses a semicolon."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line review.")
    parser.add_argument("destination", nargs="?", type=Path, default="/output/entry.txt")
    destination = parser.parse_args().destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(REVIEW.encode("utf-8"))


if __name__ == "__main__":
    main()
