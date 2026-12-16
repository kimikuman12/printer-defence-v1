"""The printer's defence: one line, printed and written to /output/entry.txt.

Revision: kept the urgent-whisper/fainting-tray image over cyan-toner
variants; it reads as the printer's own excuse on first read, brand-free.
"""
import os

LINE = "In my defence, I print perfectly until someone whispers 'urgent' — then my paper tray faints and I blink orange."

def main() -> None:
    print(LINE)
    for path in ("/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass  # best-effort only; stdout is the entry

if __name__ == "__main__":
    main()
