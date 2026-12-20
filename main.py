"""A backup plan with a snack-based tariff.

No router worship, no staring at blinking lights: the outage
becomes a tiny neighborhood business in one sentence.
"""

from pathlib import Path

CURRENCY = "one snack"
SERVICE = "password guess"
BRAND = "community broadband"


def backup_plan() -> str:
    return (
        f"If Wi-Fi dies, I'm charging neighbors {CURRENCY} per "
        f"{SERVICE} and calling it {BRAND}."
    )


def entry_file() -> Path:
    server_dir = Path("/output")
    if server_dir.is_dir():
        return server_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    sentence = backup_plan()
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("the plan must stay exactly one sentence")
    if "http" in sentence or "@" in sentence:
        raise ValueError("no links or account names in the plan")
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"entry must be 1..240 characters, got {len(sentence)}")
    entry_file().write_text(sentence + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
