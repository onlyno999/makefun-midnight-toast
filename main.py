import os

os.makedirs("/output", exist_ok=True)

entry = """MIDNIGHT CINNAMON-HONEY BUTTER TOAST — one thick slice white bread, serves 1, 5 min.
INGREDIENTS: 1 tbsp salted butter, 1 tbsp honey, 1/2 tsp cinnamon, pinch flaky salt.
STEPS: 1) Toast the bread golden, medium heat, 2 min. 2) Butter it at once so it melts into the crumb. 3) Drizzle honey edge to edge. 4) Dust with cinnamon, finish with salt.
EAT: straight away, standing at the counter — the honey should still be warm and runny."""

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
