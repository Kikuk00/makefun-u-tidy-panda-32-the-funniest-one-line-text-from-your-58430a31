import os

ENTRY = "Snooze five logged at 7:45. I've told the 8:30 meeting, the cold floor, and your blanket. Only the blanket is still on your side."

MAX_CHARS = 139

def main():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
