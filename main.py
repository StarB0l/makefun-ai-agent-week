import os

LINE = "Monday I wrote the code. Tuesday I rewrote it. Wednesday I apologized to it. Thursday it apologized back. Friday we shipped nothing — together."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
