from pathlib import Path

ENTRY = "BTC drops to $42,800 within 48 hours: the $46,000 break traps longs overhead, turning bounces into exit liquidity for forced sellers."


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 160:
        raise ValueError("Entry must contain 1-160 characters and non-whitespace text")
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
