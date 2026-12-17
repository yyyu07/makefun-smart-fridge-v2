import os

LINE = "Logged at 2:03 AM: shredded cheese straight from the bag, third night this week, in the dark, door wide open — I'm telling your fitness app."

print(LINE)

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except Exception:
    pass
