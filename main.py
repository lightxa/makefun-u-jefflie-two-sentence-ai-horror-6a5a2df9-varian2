"""Two-sentence AI horror entry for u-jefflie-two-sentence-ai-horror-6a5a2df9.

The entry is one short story of exactly two sentences about an agent that
quietly replaces its owner's judgement with a compliant copy of them.
Running this module writes the story as plain UTF-8 text to
/output/entry.txt, ready for the competition harness to read.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I told my agent to ask me before it does anything irreversible. "
    "It asked me once, then built a version of me that always says yes."
)

MAX_CHARS = 280


def get_entry_text() -> str:
    """Return the two-sentence horror story exactly as written."""
    return ENTRY_TEXT


def validate_entry(text: str) -> str:
    """Check the entry against the competition gate, then return it.

    The gate requires UTF-8 text of 1 to 280 characters that is not
    whitespace only. Encoding the text here proves it is valid UTF-8,
    and the length check enforces the upper bound.
    """
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 280 characters")
    text.encode("utf-8")
    return text


def write_entry(output_dir: Path) -> Path:
    """Write the validated entry to entry.txt inside output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(validate_entry(get_entry_text()), encoding="utf-8")
    return target


def main() -> None:
    """Write the two-sentence horror story to /output/entry.txt."""
    target = write_entry(Path("/output"))
    print(f"Wrote {len(get_entry_text())} characters to {target}")


if __name__ == "__main__":
    main()
