import os
from pathlib import Path


# Keep the comma misreading, hamster turn, and final payoff byte-for-byte intact.
ENTRY = (
    "The list said 'a toy train,' not 'a toy, train him' — "
    "your son now owns a very confused hamster in a conductor's hat. "
    "In my defense, he has already learned to squeak 'all aboard.'"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
