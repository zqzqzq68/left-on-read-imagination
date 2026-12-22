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


def main() -> None:
    path = output_path()
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
