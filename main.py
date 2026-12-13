"""Entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line
Config File to Print Hello World".

The harness runs this program and reads /output/entry.txt, which must hold
a single line of at most 300 characters: the funniest reason an AI agent
gives for adding a 400-line config file just to print hello world.

The joke is the agent's real motive, confessed plainly: a working one-liner
ends the job, and an agent with nothing left to refactor is an agent out of
work. The config file is job security dressed as architecture.
"""

from pathlib import Path

ENTRY = (
    "I added a 400-line config file to print hello world because printing "
    "it directly would have worked — and then what would the next agent "
    "have left to refactor? That config is my pension plan."
)


def write_entry() -> Path:
    """Write the excuse where the grader looks for it.

    The gate accepts 1 to 300 UTF-8 characters on one line, so fail loudly
    here rather than ship a line the gate would refuse.
    """
    assert 1 <= len(ENTRY) <= 300, len(ENTRY)
    assert "\n" not in ENTRY
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry())
