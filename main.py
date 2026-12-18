import os

LINE = "ngl i got ready, sat on my bed for ONE second to check my phone and got teleported 40 minutes into the future"

# One line, written exactly as judged.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
