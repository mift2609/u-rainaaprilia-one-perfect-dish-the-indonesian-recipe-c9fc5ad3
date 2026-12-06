#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi (Minangkabau).

Writes a single Indonesian recipe as UTF-8 text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only.
"""

import os
from pathlib import Path

# The cook runs in three stages: first the spice paste is fried until
# fragrant, then the beef simmers for hours in coconut milk until the
# milk splits and its oil rises, and finally that oil fries the meat
# down until it turns dark and nearly dry.

RECIPE = """RENDANG DAGING SAPI — Minangkabau, serves 6
Beef slow-cooked in spiced coconut milk until dark, almost black. Tender, smoky, slow heat that lingers.

Ingredients: 1 kg beef chuck, cubed; 1.5 L thick coconut milk; 3 tbsp oil. Spice paste: 12 dried red chillies, 8 shallots, 5 garlic cloves, 5 cm ginger, 5 cm galangal, 3 cm turmeric, 2 tsp coriander, 1 tsp cumin. Whole: 2 bruised lemongrass stalks, 4 kaffir lime leaves, 2 bay leaves, 1 cinnamon stick, 3 star anise, 1 tsp salt, 1 tbsp palm sugar.

1. Blend the paste smooth with a splash of water.
2. Fry it in hot oil over medium heat for 5 minutes, until fragrant and darkened.
3. Add beef and whole spices; stir 5 minutes until the meat changes colour.
4. Add coconut milk, salt and palm sugar; bring to a gentle boil.
5. Simmer on low 3-4 hours, stirring every 15 minutes, until the sauce thickens and the oil separates.
6. Cook 30 minutes more, stirring constantly, until dark brown and almost dry. Rest 10 minutes; serve with steamed rice."""


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(RECIPE, encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
