"""Write one Indonesian recipe to /output/entry.txt."""

import os

RECIPE = """Ayam Woku Belanga (Manado), serves 4
Chicken braised in a fiery turmeric-chili paste until the sauce clings, then showered with kemangi: green, hot, alive.
Ingredients: 800g skin-on bone-in chicken, cut into 8 pieces; 3 tbsp oil; paste: 8 shallots, 5 garlic, 4 candlenuts, 3cm ginger, 3cm turmeric, 6 red chilies, 8 bird's-eye chilies; 2 lemongrass, bruised; 4 kaffir lime leaves; 1 pandan leaf, knotted; 2 tomatoes, wedged; 300ml water; 1.5 tsp salt; juice of 1 lime; 2 spring onions, sliced; 2 handfuls kemangi (lemon basil).
1. Blend paste smooth; fry in oil on medium 6-8 min, stirring, until deep orange and oil beads at edges.
2. Add lemongrass, lime leaves, pandan, chicken; toss 3 min until coated and pale.
3. Add water, tomato, salt. Simmer uncovered, low, 25-30 min, turning twice, until chicken tender, juices clear, sauce coats a spoon.
4. Off heat, stir in lime juice, spring onions, kemangi; rest 2 min until leaves wilt. Chili heat first, then turmeric earth, then bright basil.
"""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
