"""One-Liner Laughs: writes the line to /output/entry.txt."""
import pathlib

TEXT = "I told my mother I am a manager now. I manage the agent that has my job. She told the neighbours. They are impressed."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
