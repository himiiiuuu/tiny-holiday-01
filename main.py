import os

TEXT = (
    "Empty Jam Jar Day: scrape the last spoonful onto toast, "
    "thank the jar for its service, and promote it to pencil holder."
)

assert 1 <= len(TEXT) <= 140
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
