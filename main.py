import os

RECIPE = """ONE PAN, ONE PERFECT OMELETTE
Whisk 3 large eggs, 2 tbsp whole milk, 1/4 tsp fine salt and a pinch of black pepper for 30 seconds until uniform and frothy.
Melt 1 tbsp salted butter in a 20 cm non-stick pan over medium heat for 1 minute, until foaming and nutty. Swirl to coat.
Pour in the eggs. Wait 20 seconds, then push set edges to the centre with a spatula, tilting the pan, 40 seconds, until the top is just glossy and barely wet.
Scatter 30 g grated Gruyere and 2 tbsp chopped chives over one half. Fold, slide onto a warm plate and rest 30 seconds. Inside: creamy, never rubbery.
Variations: (1) Mushroom-thyme: saute 50 g sliced mushrooms in the butter 2 minutes first. (2) Smoked salmon-dill: fold in 30 g salmon and 1 tsp dill instead of cheese.
Tips: (1) Room-temperature eggs set evenly; take them out 15 minutes early. (2) Never cook past glossy — eggs keep cooking off the heat. (3) Medium, not low, heat gives the golden outside in under 2 minutes."""

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
MAX_CHARS = 1000

def main():
    text = RECIPE.strip("\n")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"recipe is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
