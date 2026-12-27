import os

output_dir = "/output"  # sandbox root
entry_file = os.path.join(output_dir, "entry.txt")

os.makedirs(output_dir, exist_ok=True)

with open(entry_file, "w", encoding="utf-8") as f:
    f.write("Butter the outside, not the pan: 1cm sourdough, sharp cheddar inside with a pinch of mustard, 8 min per side on low, press under a foil-wrapped brick.")
