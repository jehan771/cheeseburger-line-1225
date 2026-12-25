# SPDX-License-Identifier: MIT
import os

LINE = "Toast pillowy bun; smash-sear thin juicy salt-pepper beef patty crisp-edged, melty American cheese, pickles, minced onion, mustard & ketchup; close hot."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
