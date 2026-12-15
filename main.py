"""One Line, Real Pain: Deploying on a Friday entry.

Writes one Friday-deploy line to /output/entry.txt: the 4:58
timestamp makes the bug's weekend in production feel scheduled.
"""

from pathlib import Path

LINE = (
    "I deployed Friday at 4:58 so the bug could enjoy the "
    "weekend in production before I meet it Monday in a status "
    "meeting."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
