"""The Printer Excuse Open entry for make.fun."""
import os

# One line, 131 characters, no trailing newline (entry text).
ENTRY = (
    "It printed memes all morning, but the moment my deadline appeared, "
    "it entered witness protection and denied ever meeting my laptop."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
