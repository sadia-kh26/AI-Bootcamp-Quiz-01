# Personal Numbers
d1 = 1
d2 = 0
d3 = 6
# System Rules
borrowing_limit = 2 + (d3 % 3)
fine_per_day = 20 + (5 * d2)
grace_period = 1 + (d1 % 2)
blocking_limit = 200 + (10 * (d1 + d2 + d3))
# Equipment Records
items = [
    {"code": "ITM10601", "name": "Arduino Kit", "quantity": 3, "borrowed": 0},
    {"code": "ITM10602", "name": "Ultrasonic Sensor", "quantity": 5, "borrowed": 0},
    {"code": "ITM10603", "name": "Camera", "quantity": 2, "borrowed": 0},
    {"code": "ITM10604", "name": "Temperature Sensor", "quantity": 4, "borrowed": 0},
    {"code": "ITM10605", "name": "Raspberry Pi", "quantity": 3, "borrowed": 0},
    {"code": "ITM10606", "name": "LED Kit", "quantity": 6, "borrowed": 0},
    {"code": "ITM10607", "name": "Breadboard", "quantity": 5, "borrowed": 0},
    {"code": "ITM10608", "name": "Motor Driver", "quantity": 3, "borrowed": 0},
    {"code": "ITM10609", "name": "Robotics Kit", "quantity": 2, "borrowed": 0},
    {"code": "ITM10610", "name": "Digital Multimeter", "quantity": 4, "borrowed": 0}
]
item_codes = set()
for item in items:
    item_codes.add(item["code"])
# Student Records
students = {
    "ST001": {"name": "Ali", "final_year": False, "fine": 0, "loans": [], "history": None},
    "ST002": {"name": "Ahmed", "final_year": True, "fine": 0, "loans": [], "history": None},
    "ST003": {"name": "Sara", "final_year": False, "fine": 0, "loans": [], "history": None},
    "ST004": {"name": "Ayesha", "final_year": True, "fine": 0, "loans": [], "history": None},
    "ST005": {"name": "Usman", "final_year": False, "fine": 0, "loans": [], "history": None},
    "ST006": {"name": "Hassan", "final_year": True, "fine": 0, "loans": [], "history": None},
    "ST007": {"name": "Fatima", "final_year": False, "fine": 0, "loans": [], "history": None},
    "ST008": {"name": "Zain", "final_year": True, "fine": 0, "loans": [], "history": None}
}
student_ids = set(students.keys())
# Linked List for Loan History
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
    def search(self, value):
        current = self.head
        while current is not None:
            if current.data == value:
                return True
            current = current.next
        return False
    def display(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next
# Stack for Undo
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()
    def is_empty(self):
        return len(self.items) == 0
    def display(self):
        print(self.items)
# Queue for Waiting List
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)
    def is_empty(self):
        return len(self.items) == 0
    def display(self):
        print(self.items)
waiting_list = Queue()
undo_stack = Stack()
# Find Equipment
def find_item(code):
    for item in items:
        if item["code"] == code:
            return item
    return None
# Add Loan History
def add_history(student_id, message):
    if students[student_id]["history"] is None:
        students[student_id]["history"] = LinkedList()
    students[student_id]["history"].insert(message)
# Calculate Chargeable Days
def calculate_chargeable_days(late_days):
    chargeable_days = 0
    for day in range(1, late_days + 1):
        if day % 7 != 1:
            chargeable_days += 1
    chargeable_days = chargeable_days - grace_period
    if chargeable_days < 0:
        chargeable_days = 0
    return chargeable_days
# Borrow Equipment
def borrow_equipment(student_id, codes):
    if student_id not in student_ids:
        print("Student does not exist.")
        return
    student = students[student_id]
    if student["fine"] > blocking_limit:
        print("Student is blocked due to unpaid fines.")
        return
    if len(codes) > borrowing_limit:
        print("Borrowing limit exceeded.")
        return
    if len(student["loans"]) + len(codes) > borrowing_limit:
        print("Student already has the maximum number of items.")
        return
    selected_items = []
    # Check all requested items first
    for code in codes:
        item = find_item(code)
        if item is None:
            print("Invalid item code:", code)
            return
        if item["quantity"] <= 0:
            print("Item is not available:", code)
            waiting_list.enqueue((student_id, code))
            return
        selected_items.append(item)
    # All items are available, so borrow them
    for item in selected_items:
        item["quantity"] -= 1
        item["borrowed"] += 1
        loan = {
            "code": item["code"],
            "late_days": 0,
            "fine": 0
        }
        student["loans"].append(loan)
        add_history(student_id, "Borrowed " + item["code"])
    undo_stack.push(("borrow", student_id, codes))
    print("Equipment borrowed successfully.")
# Return Equipment
def return_equipment(student_id, code, late_days):
    if student_id not in student_ids:
        print("Student does not exist.")
        return
    student = students[student_id]
    found_loan = None
    for loan in student["loans"]:
        if loan["code"] == code:
            found_loan = loan
            break
    if found_loan is None:
        print("This student has not borrowed this item.")
        return
    chargeable_days = calculate_chargeable_days(late_days)
    fine = chargeable_days * fine_per_day
    item = find_item(code)
    # Save information for undo
    undo_stack.push(("return", student_id, code, late_days, fine))
    student["fine"] += fine
    student["loans"].remove(found_loan)
    item["quantity"] += 1
    item["borrowed"] -= 1
    add_history(student_id, "Returned " + code)
    print("Item returned successfully.")
    print("Chargeable days:", chargeable_days)
    print("Fine: Rs.", fine)
    print("Total unpaid fine: Rs.", student["fine"])
    allocate_waiting_item(code)
# Allocate Returned Item to Waiting Student
def allocate_waiting_item(code):
    if waiting_list.is_empty():
        return
    waiting_students = []
    selected_request = None
    while not waiting_list.is_empty():
        request = waiting_list.dequeue()
        waiting_students.append(request)
    # Final-year students have priority
    for request in waiting_students:
        student_id = request[0]
        if request[1] == code and students[student_id]["final_year"]:
            selected_request = request
            break
    if selected_request is None:
        for request in waiting_students:
            if request[1] == code:
                selected_request = request
                break
    # Put remaining requests back into queue
    for request in waiting_students:
        if request != selected_request:
            waiting_list.enqueue(request)
    if selected_request is not None:
        student_id = selected_request[0]
        student = students[student_id]
        item = find_item(code)
        if student["fine"] <= blocking_limit and len(student["loans"]) < borrowing_limit:
            item["quantity"] -= 1
            item["borrowed"] += 1
            student["loans"].append({
                "code": code,
                "late_days": 0,
                "fine": 0
            })
            add_history(student_id, "Received waiting-list item " + code)
            print("Item allocated to:", student["name"])
# Undo Last Borrow or Return
def undo_last_action():
    if undo_stack.is_empty():
        print("Nothing to undo.")
        return
    action = undo_stack.pop()
    if action[0] == "borrow":
        student_id = action[1]
        codes = action[2]
        for code in codes:
            item = find_item(code)
            item["quantity"] += 1
            item["borrowed"] -= 1
            for loan in students[student_id]["loans"]:
                if loan["code"] == code:
                    students[student_id]["loans"].remove(loan)
                    break
        add_history(student_id, "Undo borrowing")
    elif action[0] == "return":
        student_id = action[1]
        code = action[2]
        late_days = action[3]
        fine = action[4]
        item = find_item(code)
        item["quantity"] -= 1
        item["borrowed"] += 1
        students[student_id]["fine"] -= fine
        students[student_id]["loans"].append({
            "code": code,
            "late_days": late_days,
            "fine": fine
        })
        add_history(student_id, "Undo return")
    print("Last action undone.")
# Display All Equipment
def display_items():
    print("\n===== EQUIPMENT =====")
    for item in items:
        print(item["code"], item["name"],
              "Available:", item["quantity"],
              "Borrowed:", item["borrowed"])
# Display Student Records
def display_students():
    print("\n===== STUDENTS =====")
    for student_id in students:
        student = students[student_id]
        print(student_id, student["name"],
              "Fine: Rs.", student["fine"],
              "Borrowed Items:", len(student["loans"]))
# Display Loan History
def display_history(student_id):
    if student_id not in student_ids:
        print("Student does not exist.")
        return
    history = students[student_id]["history"]
    if history is None:
        print("No loan history.")
    else:
        history.display()
# Binary Search by Item Code
def binary_search(code):
    codes = []
    for item in items:
        codes.append(item["code"])
    # Arrange codes in ascending order using simple comparison
    for i in range(len(codes)):
        for j in range(0, len(codes) - i - 1):
            if codes[j] > codes[j + 1]:
                codes[j], codes[j + 1] = codes[j + 1], codes[j]
    low = 0
    high = len(codes) - 1
    while low <= high:
        mid = (low + high) // 2
        if codes[mid] == code:
            return True
        elif codes[mid] < code:
            low = mid + 1
        else:
            high = mid - 1
    return False
# Top Three Most Borrowed Items
def top_three_items():
    copied_items = []
    for item in items:
        copied_items.append({
            "name": item["name"],
            "borrowed": item["borrowed"]
        })
    for i in range(len(copied_items)):
        for j in range(0, len(copied_items) - i - 1):
            if copied_items[j]["borrowed"] < copied_items[j + 1]["borrowed"]:
                copied_items[j], copied_items[j + 1] = (
                    copied_items[j + 1],
                    copied_items[j]
                )
    print("\n===== TOP THREE ITEMS =====")
    for i in range(3):
        print(copied_items[i]["name"],
              "- Borrowed:", copied_items[i]["borrowed"])
# Display Rules
def display_rules():
    print("\n===== SYSTEM RULES =====")
    print("Borrowing Limit:", borrowing_limit)
    print("Fine Per Day: Rs.", fine_per_day)
    print("Grace Period:", grace_period, "days")
    print("Blocking Limit: Rs.", blocking_limit)
# Main Menu
while True:
    print("\n===== LAB EQUIPMENT LENDING SYSTEM =====")
    print("1. Display Equipment")
    print("2. Display Students")
    print("3. Borrow Equipment")
    print("4. Return Equipment")
    print("5. Display Waiting List")
    print("6. Undo Last Action")
    print("7. Display Loan History")
    print("8. Search Item Code")
    print("9. Top Three Borrowed Items")
    print("10. Display Rules")
    print("11. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        display_items()
    elif choice == "2":
        display_students()
    elif choice == "3":
        student_id = input("Enter student ID: ")
        codes = input("Enter item codes separated by commas: ")
        codes = codes.split(",")
        clean_codes = []
        for code in codes:
            clean_codes.append(code.strip())
        borrow_equipment(student_id, clean_codes)
    elif choice == "4":
        student_id = input("Enter student ID: ")
        code = input("Enter item code: ")
        late_days = int(input("Enter late days: "))
        return_equipment(student_id, code, late_days)
    elif choice == "5":
        waiting_list.display()
    elif choice == "6":
        undo_last_action()
    elif choice == "7":
        student_id = input("Enter student ID: ")
        display_history(student_id)
    elif choice == "8":
        code = input("Enter item code: ")
        if binary_search(code):
            print("Item found.")
        else:
            print("Item not found.")
    elif choice == "9":
        top_three_items()
    elif choice == "10":
        display_rules()
    elif choice == "11":
        print("Program ended.")
        break
    else:
        print("Invalid choice.")
