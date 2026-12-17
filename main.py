import os

ENTRY = """Midnight Pantry Rescue: Crispy Chickpea Egg Rice

For 1 sleepy cook, 8 minutes. Need: 1 cup leftover cooked rice, 1/2 cup canned chickpeas (drained), 1 egg, 1 tbsp oil, 1 tsp soy sauce, 1/2 tsp smoked paprika, 1 tsp vinegar, pinch of salt, 1/4 cup frozen peas (optional).

1. Heat oil in a nonstick pan, medium-high. Add chickpeas, salt, paprika. Cook 4 minutes, shaking once, until edges crisp.
2. Push chickpeas aside. Crack egg into the empty side, scramble 30 seconds, fold through.
3. Add rice and peas. Pour soy sauce over the rice, not the bare pan. Stir-fry 2 minutes until rice crackles faintly.
4. Off the heat, stir in vinegar. Taste: salty, smoky, then bright. Eat from the pan if a bowl feels like too much.

Pro tip: pat chickpeas dry on a paper towel for 60 seconds first. Wet chickpeas steam instead of crisping; that quiet minute is the difference between mush and crunch at 1 a.m.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
