import os

LINE = "Two-stage lavender: half now for depth, half day 7 for sparkle. 25g bottle: 20g perfumer's alcohol + 5g oils (100%). Top: lavender 1.25g (25%), mandarin 0.75g (15%), blackcurrant 0.40g (8%), petitgrain 0.40g (8%). Heart: orange blossom 0.60g (12%), jasmine 0.50g (10%). Base: musk 0.40g (8%), vanilla 0.30g (6%), cedar 0.25g (5%), ambergris accord 0.15g (3%). Mix base, heart, then top into alcohol; rest dark/cool, shake daily. Blotter: day 7 add rest of lavender, day 14 citrus softened not gone, day 21 wear-test. Too sharp? Swap 0.10g petitgrain for 0.10g vanilla next batch (total unchanged). Wear: citrus-lavender opening, white-floral heart, musky-vanilla drydown. Patch-test inner elbow 24h; stop if irritated, avoid broken skin/eyes, keep from flame."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
