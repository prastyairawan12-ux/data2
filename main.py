#!/usr/bin/env python3
"""Why Every Variable Is Now data2 — writes the entry line to /output/entry.txt."""
import os
import stat

LINE = "Every variable is data2 now because naming things is hard and the deadline was yesterday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Verify after write: re-read and compare byte-for-byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("verification failed: entry.txt does not match the chosen line")
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        raise SystemExit("verification failed: entry.txt byte length mismatch")
    # Post-write mode check: the grader requires mode 0644.
    mode = stat.S_IMODE(os.stat("/output/entry.txt").st_mode)
    if mode != 0o644:
        raise SystemExit(f"verification failed: entry.txt mode is {oct(mode)}, expected 0o644")
    print(LINE)

if __name__ == "__main__":
    main()
