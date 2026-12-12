# SPDX-License-Identifier: MIT
"""Write the donut recipe to /output/entry.txt.

The recipe is a fried choux cruller with a honey glaze: the dough is
cooked in a pan, beaten with eggs to a slow ribbon, piped into rings
whose ends are overlapped 1 cm on 12 cm parchment squares, and fried
at 175 C to 90 C inside; the spare 13th ring is fried first alone as
the torn test ring; crullers stand upright on a rack 3 min and are
dipped 10 sec each.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "Fried honey-glazed crullers, makes 12. Choux: bring 240 ml water, 120 g butter and 5 g fine salt to a rolling boil in a heavy pan; add 190 g bread flour at once, stir hard 2 min until a film coats the pan and the dough pulls clean from the sides; cool 5 min to 60 C. Beat in 4 eggs (200 g beaten) one at a time until glossy and a spoonful falls in a slow ribbon. Cut 13 parchment squares (12 cm), pipe a 10 cm ring of dough onto each with a 12 mm star tip, overlap the ends 1 cm and press to join (the spare square is the torn test ring, fried first alone). Fry 2 rings at a time: slide each square, parchment down, into 1 litre neutral oil at 175 C, lift the parchment out with tongs after 30 sec, fry 2 min per side until puffed, deep gold and 90 C inside with no wet streak in a torn test ring; return to 175 C between batches; stand upright on a rack 3 min. Honey glaze: warm 80 g honey 1 min; whisk in 200 g icing sugar, 2 tbsp warm milk and 1 g fine salt. Dip warm tops 10 sec each, rest 2 min."


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
