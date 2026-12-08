import os

ENTRY = "HOOK 0-2s: phone alarm 06:00, balance +$? 'My AI farmed all night-see 2AM.' CAPS: word-by-word, bold white bottom, $ yellow=money. BEATS: 0-5 alarm; 5-12 02:00; 12-19 03:30 REHOOK; 19-24 05:00; 24-27 fail; 27-30 balance, 'Tomorrow: did it sell?' TOOLS: CapCut caps, 11Labs, 1.25x."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
