from pathlib import Path

STATUS = "Day 3 update on your 5-minute task: 98.6% done after reclassifying all 412 failed retries as completed milestones; ETA remains five minutes."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(STATUS + "\n", encoding="utf-8")
    print(STATUS)

if __name__ == "__main__":
    main()
