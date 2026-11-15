# Author: Hilmar Chester
# Date: November 15, 2026
# Description: Records, searches, and summarizes personal expenses.
# Tier: Base and Intermediate Level
#
# BASE Level test outputs:
# 1.
# ===== Your Expense Records =====
# No expenses on record yet.


# 2.
# How many expenses do you want to add? 0
#
# ===== Updated Expense Records =====
# Date        Description                        Amount  Category
# ----------------------------------------------------------------------
# 2026-11-15  Bus Fare                        $ 5000.00  Transportation
# 2026-11-15  Gym                             $ 8000.00  Health


#3
# --- Expense 1 ---
# Description: I'll add Vehicles and Plants to the list
# Amount: 20000
# Category: Wants

# ===== Updated Expense Records =====
# Date        Description                        Amount  Category       
# ----------------------------------------------------------------------
# 2026-11-15  Bus Fare                        $ 5000.00  Transportation 
# 2026-11-15  Gym                             $ 8000.00  Health         
# 2026-11-15  I'll add Vehicles and Plants t  $20000.00  Wants  

#
# =============INTERMEDIATE test results :================================
#1
# Would you like to search your expenses? (yes/no): yes
# Enter a search keyword: food

# ===== Matching Expense Records =====
# Date        Description                         Amount  Category       
# -----------------------------------------------------------------------
# 2026-11-15  Eggballs                        $   600.00  Fast food      
# 2026-11-15  Grocery                         $ 12000.00  Food

#2
#Would you like to search your expenses? (yes/no): yes
# Enter a search keyword: something
# No expenses matched that keyword.

#3
# ===== Updated Expense Records =====
# Date        Description                         Amount  Category       
# -----------------------------------------------------------------------
# 2026-11-15  Eggballs                        $   600.00  Fast food      
# 2026-11-15  Gym                             $  8000.00  Health         
# 2026-11-15  Grocery                         $ 12000.00  Food           

# Would you like to search your expenses? (yes/no): no

# ===== Spending by Category =====
# Food               $12000.00
# Health             $ 8000.00
# Fast food          $  600.00
# ========================================
# Thank you for using Expense Tracker. Goodbye!

#4
# ===== Updated Expense Records =====
# Date        Description                         Amount  Category       
# -----------------------------------------------------------------------
# 2026-11-15  Eggballs                        $   600.00  Fast food      
# 2026-11-15  Gym                             $  8000.00  Health         
# 2026-11-15  Grocery                         $ 12000.00  Food           
# 2026-11-15  Vitamins                        $  3000.00  Health         

# Would you like to search your expenses? (yes/no): no

# ===== Spending by Category =====
# Food               $12000.00
# Health             $11000.00
# Fast food          $  600.00
# ========================================

#5
# 2026-11-15,Vitamins,,3000.00,Health  - Extra comma in description, but the program should handle it by replacing commas with spaces in the description field.

# Something went wrong while running the tracker: A record in expenses.csv does not contain four fields.
# Thank you for using Expense Tracker. Goodbye!
import os
import csv
import datetime


CSV_HEADER = ["Date", "Description", "Amount", "Category"]


def build_record(description, amount, category):
    """Build one comma-separated record, keeping the Base Level format."""
    date_string = str(datetime.date.today())

    # Replace commas so the required comma-separated record keeps four fields.
    short_description = description.replace(",", " ")[:30]
    clean_category = category.replace(",", " ").strip()
    formatted_amount = f"{amount:.2f}"

    return ",".join(
        [date_string, short_description, formatted_amount, clean_category]
    )


def load_records(filename):
    """Read CSV expense rows, returning an empty list if the file is absent."""
    if not os.path.exists(filename):
        return []

    records = []

    try:
        with open(filename, "r", newline="") as expense_file:
            reader = csv.reader(expense_file)

            for row in reader:
                if not row or row == CSV_HEADER:
                    continue

                if len(row) != 4:
                    raise ValueError(
                        "A record in expenses.csv does not contain four fields."
                    )

                records.append(row)

    except FileNotFoundError:
        # The file could be removed after the existence check.
        return []

    return records


def save_record(filename, record):
    """Append a record with csv.writer and add a header for a new file."""
    file_is_new = not os.path.exists(filename)
    record_fields = next(csv.reader([record]))

    with open(filename, "a", newline="") as expense_file:
        writer = csv.writer(expense_file)

        if file_is_new:
            writer.writerow(CSV_HEADER)

        writer.writerow(record_fields)


def display_records(records):
    """Print expense records in aligned columns, or an empty-list message."""
    if not records:
        print("No expenses on record yet.")
        return

    print(
        f"{'Date':<12}"
        f"{'Description':<32}"
        f"{'Amount':>10}  "
        f"{'Category':<15}"
    )
    print("-" * 71)

    for record in records:
        date, description, amount, category = record

        print(
            f"{date:<12}"
            f"{description:<32}"
            f"${float(amount):>9.2f}  "
            f"{category:<15}"
        )


def search_expenses(records, keyword):
    """Return records whose description or category contains the keyword."""
    matching_records = []
    search_word = keyword.lower()

    for record in records:
        description = record[1].lower()
        category = record[3].lower()

        if search_word in description or search_word in category:
            matching_records.append(record)

    return matching_records


def calculate_totals(records):
    """Return category totals as tuples, sorted from highest to lowest."""
    category_totals = []

    for record in records:
        category = record[3]
        amount = float(record[2])
        category_found = False

        for index in range(len(category_totals)):
            saved_category, saved_total = category_totals[index]

            if saved_category == category:
                category_totals[index] = (category, saved_total + amount)
                category_found = True
                break

        if not category_found:
            category_totals.append((category, amount))

    category_totals.sort(key=lambda item: item[1], reverse=True)
    return category_totals


if __name__ == "__main__":
    filename = "expenses.csv"

    try:
        print("===== Your Expense Records =====")
        current_records = load_records(filename)
        display_records(current_records)

        number_of_expenses = int(
            input("\nHow many expenses do you want to add? ")
        )

        for expense_number in range(number_of_expenses):
            print(f"\n--- Expense {expense_number + 1} ---")

            description = input("Description: ")
            amount = float(input("Amount: "))
            category = input("Category: ")

            record = build_record(description, amount, category)
            save_record(filename, record)

        print("\n===== Updated Expense Records =====")
        updated_records = load_records(filename)
        display_records(updated_records)

        search_choice = input(
            "\nWould you like to search your expenses? (yes/no): "
        ).strip().lower()

        if search_choice == "yes":
            keyword = input("Enter a search keyword: ")
            matching_records = search_expenses(updated_records, keyword)

            if matching_records:
                print("\n===== Matching Expense Records =====")
                display_records(matching_records)
            else:
                print("No expenses matched that keyword.")

        totals = calculate_totals(updated_records)
        print("\n===== Spending by Category =====")

        if totals:
            for category, total in totals:
                print(f"{category:<18} ${total:>8.2f}")
        else:
            print("No expenses to total yet.")

        print("=" * 40)

    except Exception as error:
        print(f"Something went wrong while running the tracker: {error}")

    finally:
        print("Thank you for using Expense Tracker. Goodbye!")
