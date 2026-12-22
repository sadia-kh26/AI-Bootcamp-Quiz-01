# AI Boot Camp – Quiz #01

## Student Information
- **Registration Number:** 106
- **Personal Digits:** d1 = 1, d2 = 0, d3 = 6
- **Programming Language:** Python
- **Database Language:** SQL
- **Projects:** Lab Equipment Lending System & Canteen Sales Investigation

---

# Project 1: Lab Equipment Lending System

## Overview
A menu-based Python console application developed to manage laboratory equipment borrowing and returning. The system maintains equipment records, student information, loan history, waiting lists, and unpaid fines.

## Work Completed

1. **Data Storage**
   - Created records for 10 laboratory equipment items and 8 students.
   - Used lists, dictionaries, and sets to organize and manage records.

2. **Borrowing and Returning**
   - Developed functions for borrowing and returning equipment.
   - Applied borrowing limits and availability checks.
   - Implemented multiple-item borrowing and individual returns.

3. **Fine Calculation and Blocking**
   - Calculated fines according to late days and the given rules.
   - Applied grace periods and excluded Sundays.
   - Implemented student blocking based on unpaid fines.

4. **Waiting List**
   - Created a Queue class for managing waiting requests.
   - Implemented priority allocation for final-year students.

5. **Undo Functionality**
   - Created a Stack class.
   - Implemented undo operations for borrowing and returning.
   - Restored equipment stock and fine balances.

6. **Loan History**
   - Created Node and LinkedList classes.
   - Maintained and displayed individual student loan histories.

7. **Reports and Searching**
   - Implemented binary search for equipment codes.
   - Used manual sorting to display the top three borrowed items.

8. **SQL Operations**
   - Prepared SQL queries for SELECT, INSERT, UPDATE, and DELETE operations on student and equipment records.

---

# Project 2: Canteen Sales Investigation

## Overview
A Python-based data cleaning and analysis project designed to investigate canteen sales, calculate revenue, identify incorrect transactions, and detect suspicious cashier activity.

## Work Completed

1. **Data Cleaning**
   - Normalized item names by removing extra spaces and converting text to lowercase.
   - Converted word-based quantities into integers.
   - Cleaned recorded prices and handled blank prices.

2. **Date and Price Management**
   - Converted different date formats into YYYY-MM-DD.
   - Retrieved the correct list price according to its effective date.
   - Handled item price changes.

3. **Data Validation**
   - Identified duplicate records.
   - Separated accepted, rejected, and duplicate rows.
   - Validated quantities, prices, and refund transactions.
   - Recorded rejection reasons.

4. **Sales Analysis**
   - Calculated net revenue.
   - Generated daily and item-wise sales summaries.
   - Identified the best and worst sales days.

5. **Sets and Sorting**
   - Used sets to identify items frequently purchased together.
   - Implemented Bubble Sort to rank items according to net quantity sold.

6. **Cashier Investigation**
   - Compared recorded prices with the correct list prices.
   - Calculated undercharged amounts for each cashier.
   - Identified suspicious cashier activity and displayed supporting bill IDs.

7. **Testing**
   - Created test cases for cleaning functions and data validation.
   - Displayed PASS or FAIL results.

---

## Concepts and Techniques Used

- Python Functions and Classes
- Lists, Dictionaries, and Sets
- Stack, Queue, and Linked Lists
- Loops and Conditional Statements
- Searching and Sorting Algorithms
- Data Cleaning and Validation
- Basic Data Analysis
- SQL CRUD Operations
- Testing and Debugging

---

## Repository Structure

```text
AI-Boot-Camp-Quiz-01/
│
├── README.md
├── quiz1.py
├── queries.sql
├── canteen_data_generator.py
├── project2.py
├── data_106.py
└── key_106.txt
```

## File Descriptions

| File Name | Description |
|---|---|
| `README.md` | Project documentation and overview. |
| `quiz1.py` | Python implementation of the Lab Equipment Lending System. |
| `queries.sql` | SQL queries for student and equipment records. |
| `canteen_data_generator.py` | Instructor-provided data generation script. |
| `project2.py` | Data cleaning, sales analysis, and cashier investigation. |
| `data_106.py` | Provided canteen sales and price data. |
| `key_106.txt` | Reference results for checking the generated dataset. |

## Conclusion

Both projects demonstrate the practical use of Python programming, data structures, algorithms, SQL operations, data cleaning, and data analysis. They provide experience in developing solutions for equipment management and investigating sales transactions using programming concepts.
