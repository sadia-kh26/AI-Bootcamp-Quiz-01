from data_106 import sales, prices
# ==========================================
# PROJECT 2: CANTEEN SALES INVESTIGATION
# Registration: 106
# ==========================================
ITEMS = ["samosa", "chai", "biryani", "burger",
         "paratha", "juice", "fries", "sandwich"]
CASHIERS = ["C1", "C2", "C3", "C4"]
WORDS = {"one": 1, "two": 2, "three": 3}
# ==========================================
# STAGE 1: CLEAN TEXT AND NUMBERS
# ==========================================
def clean_item(item):
    item = item.strip().lower()
    if item in ITEMS:
        return item
    return ""
def clean_quantity(quantity):
    quantity = quantity.strip().lower()
    if quantity in WORDS:
        return WORDS[quantity]
    try:
        return int(quantity)
    except:
        return None
def clean_date(date):
    date = date.strip()
    if len(date) == 10 and date[4] == "-":
        return date
    if len(date) == 10 and date[2] == "/":
        day = date[0:2]
        month = date[3:5]
        year = date[6:10]
        return year + "-" + month + "-" + day
    return ""
def clean_price(price, item, date):
    price = price.strip()
    if price == "":
        return get_list_price(item, date)
    price = price.replace("Rs.", "")
    price = price.strip()
    try:
        return int(price)
    except:
        return None
# ==========================================
# STAGE 2: DATE AND PRICE LIST
# ==========================================
def get_list_price(item, date):
    correct_price = None
    latest_date = ""
    for price_row in prices:
        price_item = price_row[0].strip().lower()
        price_value = int(price_row[1])
        effective_date = clean_date(price_row[2])
        if price_item == item and effective_date <= date:
            if effective_date >= latest_date:
                latest_date = effective_date
                correct_price = price_value
    return correct_price
# ==========================================
# STAGE 3: REMOVE BAD ROWS
# ==========================================
accepted = []
rejected = []
duplicates = []
seen_rows = set()
for row in sales:
    bill = row[0].strip()
    date = clean_date(row[1])
    cashier = row[2].strip().upper()
    item = clean_item(row[3])
    quantity = clean_quantity(row[4])
    if date == "":
        rejected.append([row, "Invalid date"])
        continue
    if item == "":
        rejected.append([row, "Invalid item"])
        continue
    if quantity is None:
        rejected.append([row, "Invalid quantity"])
        continue
    if cashier not in CASHIERS:
        rejected.append([row, "Invalid cashier"])
        continue
    if quantity == 0:
        rejected.append([row, "Zero quantity"])
        continue
    if quantity < 0:
        if quantity < -3:
            rejected.append([row, "Invalid refund quantity"])
            continue
    price = clean_price(row[5], item, date)
    if price is None or price < 0:
        rejected.append([row, "Invalid price"])
        continue
    if quantity > 0 and price == 0:
        rejected.append([row, "Invalid sale price"])
        continue
    cleaned_row = [bill, date, cashier, item, quantity, price]
    # Check duplicates after cleaning
    duplicate_key = tuple(cleaned_row)
    if duplicate_key in seen_rows:
        duplicates.append(row)
        continue
    seen_rows.add(duplicate_key)
    accepted.append(cleaned_row)
# Check refunds against sales on the same bill
final_accepted = []
for row in accepted:
    bill = row[0]
    item = row[3]
    quantity = row[4]
    if quantity < 0:
        matching_sale = False
        for sale in accepted:
            if (sale[0] == bill and
                sale[3] == item and
                sale[4] > 0):
                matching_sale = True
        if matching_sale:
            final_accepted.append(row)
        else:
            rejected.append([row, "Refund without matching sale"])
    else:
        final_accepted.append(row)
accepted = final_accepted
# ==========================================
# CHECK TOTAL ROWS
# ==========================================
total_rows = len(sales)
accepted_count = len(accepted)
rejected_count = len(rejected)
duplicate_count = len(duplicates)
print("\n========== DATA CLEANING REPORT ==========")
print("Total raw rows:", total_rows)
print("Accepted rows:", accepted_count)
print("Rejected rows:", rejected_count)
print("Duplicate rows:", duplicate_count)
print("Check:",
      accepted_count + rejected_count + duplicate_count)
if total_rows == accepted_count + rejected_count + duplicate_count:
    print("PASS: Total rows matched")
else:
    print("FAIL: Total rows did not match")
# ==========================================
# STAGE 4: SALES ANALYSIS
# ==========================================
net_revenue = 0
daily_sales = {}
item_sales = {}
for item in ITEMS:
    item_sales[item] = 0
for row in accepted:
    bill = row[0]
    date = row[1]
    cashier = row[2]
    item = row[3]
    quantity = row[4]
    price = row[5]
    amount = quantity * price
    net_revenue = net_revenue + amount
    if date not in daily_sales:
        daily_sales[date] = 0
    daily_sales[date] = daily_sales[date] + amount
    item_sales[item] = item_sales[item] + quantity
print("\n========== SALES ANALYSIS ==========")
print("Net Revenue: Rs.", net_revenue)
print("\nDaily Sales:")
for date in daily_sales:
    print(date, "Rs.", daily_sales[date])
print("\nItem-wise Net Quantity:")
for item in item_sales:
    print(item, item_sales[item])
# Best and worst day
best_day = ""
worst_day = ""
for date in daily_sales:
    if best_day == "":
        best_day = date
        worst_day = date
    if daily_sales[date] > daily_sales[best_day]:
        best_day = date
    if daily_sales[date] < daily_sales[worst_day]:
        worst_day = date
print("\nBest Day:", best_day)
print("Best Day Revenue: Rs.", daily_sales[best_day])
print("\nWorst Day:", worst_day)
print("Worst Day Revenue: Rs.", daily_sales[worst_day])
# ==========================================
# STAGE 5: SETS AND SORTING
# ==========================================
# Find items bought together
bill_items = {}
for row in accepted:
    bill = row[0]
    item = row[3]
    quantity = row[4]
    if quantity > 0:
        if bill not in bill_items:
            bill_items[bill] = set()
        bill_items[bill].add(item)
pair_count = {}
for bill in bill_items:
    items_in_bill = list(bill_items[bill])
    for i in range(len(items_in_bill)):
        for j in range(i + 1, len(items_in_bill)):
            item1 = items_in_bill[i]
            item2 = items_in_bill[j]
            if item1 > item2:
                item1, item2 = item2, item1
            pair = (item1, item2)
            if pair not in pair_count:
                pair_count[pair] = 0
            pair_count[pair] = pair_count[pair] + 1
print("\n========== ITEMS BOUGHT TOGETHER ==========")
best_pair = None
highest_pair_count = 0
for pair in pair_count:
    if pair_count[pair] > highest_pair_count:
        highest_pair_count = pair_count[pair]
        best_pair = pair
if best_pair is not None:
    print("Most common pair:", best_pair)
    print("Number of bills:", highest_pair_count)
else:
    print("No item pairs found")
# Own sorting function: Bubble Sort
def sort_items(item_dictionary):
    item_list = list(item_dictionary.keys())
    for i in range(len(item_list)):
        for j in range(0, len(item_list) - i - 1):
            if item_dictionary[item_list[j]] < item_dictionary[item_list[j + 1]]:
                temp = item_list[j]
                item_list[j] = item_list[j + 1]
                item_list[j + 1] = temp
    return item_list
ranked_items = sort_items(item_sales)
print("\n========== ITEM RANKING ==========")
rank = 1
for item in ranked_items:
    print(rank, item, "Net Quantity:", item_sales[item])
    rank = rank + 1
# ==========================================
# STAGE 6: CASHIER INVESTIGATION
# ==========================================
undercharged = {}
proof_bills = {}
for cashier in CASHIERS:
    undercharged[cashier] = 0
    proof_bills[cashier] = []
for row in accepted:
    bill = row[0]
    date = row[1]
    cashier = row[2]
    item = row[3]
    quantity = row[4]
    recorded_price = row[5]
    # Only positive sales are checked for undercharging
    if quantity > 0:
        correct_price = get_list_price(item, date)
        if correct_price is not None:
            difference = correct_price - recorded_price
            if difference > 0:
                amount = difference * quantity
                undercharged[cashier] = undercharged[cashier] + amount
                if bill not in proof_bills[cashier]:
                    proof_bills[cashier].append(bill)
print("\n========== CASHIER INVESTIGATION ==========")
for cashier in CASHIERS:
    print(cashier, "Undercharged Amount: Rs.", undercharged[cashier])
suspicious_cashier = CASHIERS[0]
for cashier in CASHIERS:
    if undercharged[cashier] > undercharged[suspicious_cashier]:
        suspicious_cashier = cashier
print("\nSuspicious Cashier:", suspicious_cashier)
print("Total Undercharged Amount: Rs.",
      undercharged[suspicious_cashier])
print("Proof Bill IDs:")
count = 0
for bill in proof_bills[suspicious_cashier]:
    if count < 3:
        print(bill)
        count = count + 1
# ==========================================
# STAGE 7: TESTING
# ==========================================
print("\n========== TEST CASES ==========")
def test_case(test_name, condition):
    if condition:
        print(test_name, ": PASS")
    else:
        print(test_name, ": FAIL")
test_case(
    "Test 1: Clean lowercase item",
    clean_item("chai") == "chai"
)
test_case(
    "Test 2: Clean uppercase item",
    clean_item("  CHAI ") == "chai"
)
test_case(
    "Test 3: Convert word quantity",
    clean_quantity("two") == 2
)
test_case(
    "Test 4: Convert numeric quantity",
    clean_quantity("3") == 3
)
test_case(
    "Test 5: Convert date format",
    clean_date("15/11/2026") == "2026-11-15"
)
test_case(
    "Test 6: Clean price with Rs.",
    clean_price("Rs. 120", "juice", "2026-11-01") == 120
)
test_case(
    "Test 7: Reject zero quantity",
    clean_quantity("0") == 0
)
test_case(
    "Test 8: Reject invalid item",
    clean_item("pizza") == ""
)
print("\n========== INVESTIGATION COMPLETE ==========")
