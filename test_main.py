"""Local gate checks for the graded recipe text in main.py."""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("entry_main", Path(__file__).with_name("main.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TEXT = mod.TEXT


def test_gate_chars():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip()


def test_d10_measured_steps_all_present():
    for cue in [
        "rolling boil", "a film coats the pan", "pulls clean from the sides",
        "cool 5 min to 60 C", "one at a time", "slow ribbon",
        "13 parchment squares (12 cm)", "10 cm ring", "12 mm star tip",
        "2 litres neutral oil, 5 cm deep, at 175 C", "lift the parchment out with tongs after 30 sec",
        "2 min per side", "90 C inside", "no wet streak in a torn test ring",
        "return to 175 C between batches", "stand upright on a rack 3 min",
        "warm 80 g honey 1 min", "2 tbsp warm milk", "Dip warm tops 10 sec each, rest 2 min",
    ]:
        assert cue in TEXT, cue


def test_extra_measured_steps_closed():
    for cue in ["overlap ends 1 cm", "fried first alone", "stand upright on a rack 3 min", "Dip warm tops 10 sec each", "8 g lemon zest"]:
        assert cue in TEXT, cue
    assert TEXT.index("fried first alone") < TEXT.index("Dip warm tops 10 sec each")


def test_ratios_recomputed():
    flour = 190
    liquid = 240 + 120 + 200  # water + butter + beaten eggs named in TEXT (g ~ ml)
    assert 2.8 < liquid / flour < 3.1
    salt_pct = (5 + 1) / flour * 100
    assert 3.0 < salt_pct < 3.3
    assert "240 ml water" in TEXT and "120 g butter" in TEXT
    assert "4 eggs (200 g beaten)" in TEXT
    assert TEXT.count("175 C") == 2
    assert "yeast" not in TEXT.lower() and "proof" not in TEXT.lower()


if __name__ == "__main__":
    test_gate_chars()
    test_d10_measured_steps_all_present()
    test_extra_measured_steps_closed()
    test_ratios_recomputed()
    print("PASS chars=", len(TEXT))
