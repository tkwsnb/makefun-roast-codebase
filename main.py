from pathlib import Path

SETUP = (
    "My codebase has 14 TODOs from 2019, a function called doStuff2_final_FINAL, "
    "and a comment that just says 'sorry'"
)
PUNCHLINE = "the sorry is the only honest documentation in the repo."
ENTRY = " — ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
