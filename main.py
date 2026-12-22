"""Write one excuse for leaving someone on read.

The joke is the gap between composing a reply and sending it: the
reply felt so complete in the narrator's head that they mistook the
mental draft for a delivered message.  The closing twist turns the
read receipt itself into the thing imagination cannot produce.
"""

from pathlib import Path


EXCUSE = (
    "Sorry, I drafted such a good reply in my head that I genuinely "
    "thought I'd sent it, and it turns out my imagination doesn't do "
    "read receipts."
)


def output_path() -> Path:
    """Return the harness output path, with a local fallback for testing."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def validate(text: str) -> str:
    """Keep the entry to one clean sentence inside the size gate."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 240:
        raise ValueError("excuse must be between 1 and 240 characters")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "http" in cleaned or "@" in cleaned:
        raise ValueError("excuse must carry no links or handles")
    return cleaned


def main() -> None:
    excuse = validate(EXCUSE)
    path = output_path()
    path.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
