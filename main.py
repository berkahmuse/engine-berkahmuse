from pathlib import Path

ENTRY = """Ikan Bakar Rica-Rica Manado (2 servings)
Charred mackerel under fiery Manado chili relish: smoky skin, juicy flesh, lime-bright heat.
Ingredients: 2 mackerel (600 g), cleaned; 2 tbsp lime juice; 1 tsp salt; 2 tbsp coconut oil; 12 red bird's-eye chilies; 6 curly red chilies; 8 shallots; 3 garlic cloves; 2 cm ginger; 2 lemongrass stalks, bruised; 4 kaffir lime leaves, torn; 1 tomato, diced; 1 tsp sugar; handful kemangi leaves.
1. Score each fish 3 times per side; rub with lime and half the salt, rest 15 minutes, pat dry.
2. Coarsely pound chilies, shallots, garlic and ginger (chunky, not smooth).
3. Fry paste in oil over medium heat 5 minutes until glossy and fragrant; add lemongrass, lime leaves, tomato, sugar and remaining salt, cook 3 minutes until thick.
4. Grill fish over medium-high coals/grill pan 6-7 minutes per side, basting twice with rica, until skin blisters and flesh flakes opaque.
5. Spoon remaining rica over, scatter kemangi, rest 2 minutes, serve hot with rice.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
