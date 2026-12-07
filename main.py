"""The 2027 Chaos Forecast Open.

One line, at most 140 characters, forecasting the chaos of the 2027
economic crisis. Candidates are scored on the brief's weights: the
line must forecast that crisis, show a specific scene or figure that
could be photographed or quoted, read like something built to be
remembered and repeated, trace the shock to prices, wages, credit or
trade, and need no explanation.
"""

import os

GATE_MIN, GATE_MAX = 1, 140

CANDIDATES = [
    "By June 2027, bread costs more at 6 p.m. than at 6 a.m., and "
    "bakeries chalk prices by the hour like train departures.",
    "In 2027 the supermarket prints prices in pencil, and the "
    "cashier whispers, 'That was this morning's price.'",
    "2027: rent due in dollars, wages paid in promises, and the "
    "landlord accepts half in rice until the bank opens.",
    "In 2027, credit cards get declined for 'insufficient future' "
    "and the ATM prints IOUs instead of receipts.",
    "By 2027 the queue at the pawnshop is longer than the queue at "
    "the bank, and both open at nine.",
    "In 2027, landlords list rent by the week, employers pay by "
    "the day, and nobody signs anything longer than a receipt.",
    "2027 chaos: the price tag gets a date stamp, the wage gets an "
    "expiry date, and cash gets a curfew.",
    "In 2027 the bakery sells yesterday's bread at today's price "
    "and calls the difference a forecast.",
    "By 2027, the bus fare changes twice per route, and the "
    "driver announces each new price like a weather update.",
    "In 2027, landlords ask for rent in advance, employers pay in "
    "arrears, and the calendar is the only thing anyone trusts.",
]

# A scene that could be photographed: bakery, shelf, queue, ATM, rent.
SCENE = ("bakery", "bakeries", "supermarket", "queue", "atm", "rent",
         "cashier", "pawnshop", "price tag", "receipt")
# Believable economics: prices, wages, credit, banks, trade.
ECON = ("price", "wage", "credit", "bank", "rent", "costs", "pay",
        "dollars", "cash")
# Quotable, repeatable endings.
PUNCH = ("train departures.", "morning's price.'", "bank opens.",
         "instead of receipts.", "open at nine.", "a receipt.",
         "a curfew.", "a forecast.", "a weather update.",
         "anyone trusts.")


def score(text):
    low = text.lower()
    points = 0
    if "2027" in text:
        points += 6                               # the 2027 crisis itself
    points += 4 * sum(w in low for w in SCENE)    # a photographable scene
    points += 3 * sum(w in low for w in ECON)     # chaos as economics
    points += 3 * sum(ch.isdigit() for ch in text)  # a hard number
    if text.endswith(PUNCH):
        points += 6                               # built to be repeated
    if "'" in text or "like " in low or "instead of" in low:
        points += 3                               # an image, not a volume
    if "\n" in text:
        points -= 50                              # one line
    if len(text) > GATE_MAX:
        points -= 100                             # hard gate
    points -= abs(len(text) - 115) // 20          # specific, not padded
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert GATE_MIN <= len(best) <= GATE_MAX, f"gate: {len(best)} chars"
    assert best.strip(), "gate: blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(best)


if __name__ == "__main__":
    main()
