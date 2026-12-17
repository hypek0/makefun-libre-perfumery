import os

LINE = "20g bottle: 16g perfumer's alcohol + 4g oils (100%): lavender 1.20g (30%), mandarin 0.60g (15%), orange blossom 0.50g (12.5%), jasmine 0.40g (10%), blackcurrant 0.30g (7.5%), petitgrain 0.30g (7.5%), musk 0.30g (7.5%), vanilla 0.20g (5%), cedar 0.15g (3.75%), ambergris accord 0.05g (1.25%). Add base, heart, then top; split lavender half now, half day 7 for sparkle. Rest dark 14 days, shake daily; checkpoint day 7: lavender should soften, not vanish. Patch-test inner elbow 24h; keep from flame."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
