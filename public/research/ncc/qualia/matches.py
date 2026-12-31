"""NCC-1g. Synthetic waking and dream reports. Run with Python 3.8+."""
from itertools import permutations
from statistics import mean

# Deliberately different mappings for the same three symbols.
WAKING = {"Ada": {"A": "red", "B": "blue", "C": "gold"},
          "Jo": {"A": "gold", "B": "red", "C": "blue"}}
# None = no usable color report. "none" = explicitly reported no color.
DREAMS = {"Ada": [("A", "red"), ("B", "blue"), ("C", "gold"), ("B", None)],
          "Jo": [("A", "gold"), ("B", "red"), ("C", "none"), ("A", "blue")]}


def compare(mapping, reports):
    usable = [(symbol, color) for symbol, color in reports if color is not None]
    if not usable:
        return None

    def score(key):
        return mean(key[symbol] == color for symbol, color in usable)

    # Shuffle the waking key, keeping repeated dream symbols together.
    baseline = mean(score(dict(zip(mapping, colors)))
                    for colors in permutations(mapping.values()))
    return len(usable), len(reports) - len(usable), score(mapping), baseline


if __name__ == "__main__":
    for person, key in WAKING.items():
        result = compare(key, DREAMS[person])
        if result is None:
            print(person, "no usable reports")
            continue
        n, missing, match, baseline = result
        print(f"{person}: usable={n} missing={missing} match={match:.1%} shuffled={baseline:.1%}")
