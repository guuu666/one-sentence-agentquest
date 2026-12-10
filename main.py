import os
from pathlib import Path

TEXT = """Give every 7-day streak holder one monthly streak freeze, so a single missed day pauses instead of resetting the streak and more holders keep checking in toward the next milestone badge.
"""


def main() -> None:
    os.umask(0o022)
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(TEXT, encoding="utf-8")
            candidate.chmod(0o644)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
