"""INSTRUCTOR ONLY. Do not share this script or the key files with students.
Usage: python canteen_data_generator.py 047 112 ...   (last 3 digits of each registration number)
Creates data_XXX.py (give to student) and key_XXX.txt (keep)."""
import random, sys

ITEMS = {"samosa": 40, "chai": 60, "biryani": 250, "burger": 220,
         "paratha": 80, "juice": 120, "fries": 150, "sandwich": 180}
CASHIERS = ["C1", "C2", "C3", "C4"]
WORDS = {1: "one", 2: "two", 3: "three"}

def build(reg):
    d1, d2, d3 = (int(c) for c in reg)
    rng = random.Random("uow-" + reg)
    item = list(ITEMS)[d3]  if d3 < len(ITEMS) else list(ITEMS)[d3 - len(ITEMS)]
    change_day = 8 + d2
    new_price = ITEMS[item] + 10 + 5 * d1
    thief = rng.choice(CASHIERS)
    list_price = lambda it, day: new_price if it == item and day >= change_day else ITEMS[it]

    rows, clean, rejected, leak = [], 0, 0, {c: 0 for c in CASHIERS}
    revenue, qty_sold = 0, {i: 0 for i in ITEMS}

    def add(bill, day, cashier, it, qty, price, blank=False, word=False):
        nonlocal clean, revenue
        name = rng.choice([it, it.upper(), it.title(), "  " + it + " "])
        date = rng.choice([f"2026-11-{day:02d}", f"{day:02d}/11/2026"])
        q = WORDS[qty] if word else str(qty)
        p = "" if blank else rng.choice([str(price), f"Rs. {price}"])
        rows.append([bill, date, cashier, name, q, p])
        clean += 1
        revenue += qty * price
        qty_sold[it] += qty

    bill = 1000
    for day in range(1, 31):
        for _ in range(rng.randint(8, 12)):
            bill += 1
            cashier = rng.choice(CASHIERS)
            for it in rng.sample(list(ITEMS), rng.randint(1, 3)):
                qty = rng.randint(1, 3)
                price = list_price(it, day)
                cheat = rng.random() < (0.30 if cashier == thief else 0.01)
                if cheat:
                    price -= 20
                    leak[cashier] += 20 * qty
                blank = not cheat and rng.random() < 0.05
                add(bill, day, cashier, it, qty, price, blank, rng.random() < 0.04)
                if not cheat and rng.random() < 0.03:
                    add(bill, day, cashier, it, -1, price)

    # exact duplicates (same content, possibly written differently)
    for row in rng.sample(rows, 25 + d3):
        copy = row[:]
        copy[3] = copy[3].strip().upper()
        rows.append(copy)
    duplicates = 25 + d3
    for _ in range(6 + d2):                      # zero quantity
        bill += 1
        rows.append([bill, "2026-11-15", rng.choice(CASHIERS), "chai", "0", "60"])
        rejected += 1
    for _ in range(4 + d1):                      # refund with no matching sale
        bill += 1
        rows.append([bill, "20/11/2026", rng.choice(CASHIERS), "burger", "-2", "220"])
        rejected += 1
    rng.shuffle(rows)

    price_rows = [(it, str(p), "2026-11-01") for it, p in ITEMS.items()]
    price_rows.append((item, str(new_price), f"2026-11-{change_day:02d}"))
    with open(f"data_{reg}.py", "w") as f:
        f.write("# (bill_id, date, cashier, item, qty, unit_price)\nsales = [\n")
        f.writelines(f"    {tuple(str(v) for v in r)},\n" for r in rows)
        f.write("]\n\n# (item, price, effective_from)\nprices = [\n")
        f.writelines(f"    {r},\n" for r in price_rows)
        f.write("]\n")
    with open(f"key_{reg}.txt", "w") as f:
        f.write(f"raw rows: {len(rows)}\nduplicate rows: {duplicates}\nrejected rows: {rejected}\n"
                f"clean rows (incl. valid refunds): {clean}\nnet revenue: {revenue}\n"
                f"top item by net quantity: {max(qty_sold, key=qty_sold.get)}\n"
                f"suspicious cashier: {thief}\nunder-charged amount per cashier: {leak}\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for reg in sys.argv[1:]:
        if len(reg) != 3 or not reg.isdigit():
            sys.exit(f"Need exactly 3 digits, got: {reg}")
        build(reg)
        print("done", reg)
