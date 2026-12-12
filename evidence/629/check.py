"""Count all palette separators for the unsuccessful 39-list search."""
import json
from itertools import product
from pathlib import Path

left, right = json.loads(Path(__file__).with_name("lists.json").read_text())
if len(left) + len(right) != 39 or not all(
    len(row) == len(set(row)) == 4 and all(type(i) is int and 0 <= i < 12 for i in row)
    for row in left + right
):
    raise ValueError("invalid list assignment")

valid = []
for bits in product((False, True), repeat=12):
    red = {i for i, on in enumerate(bits) if on}
    if all(red.intersection(row) for row in left) and all(not red.issuperset(row) for row in right):
        valid.append(sorted(red))
if len(valid) != 19:
    raise ArithmeticError("unexpected number of separators")
print("Valid separators", len(valid), "example red set", valid[0])
