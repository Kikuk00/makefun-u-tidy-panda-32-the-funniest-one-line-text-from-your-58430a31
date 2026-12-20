import os

ENTRY = "Snooze five logged at 7:45. I have told the 8:30 meeting, the cold floor, and the blanket. Only the blanket is still on your side."

def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
