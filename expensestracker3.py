import csv
import os
from datetime import datetime

file_name = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(file_name):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

while True:
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expense")
    print("4. Category-wise Expense Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # OPTION 1: ADD EXPENSE
    if choice == "1":
        date = datetime.now().strftime("%Y-%m-%d")
        category = input("Enter expense category (Food/Travel/etc): ")
        amount = float(input("Enter amount: "))
        description = input("Enter description: ")

        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        print("✅ Expense added successfully!")

    # OPTION 2: VIEW EXPENSES
    elif choice == "2":
        print("\n----- ALL EXPENSES -----")
        with open(file_name, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print("{:<12} {:<15} {:<10} {}".format(*row))

    # OPTION 3: TOTAL EXPENSE
    elif choice == "3":
        total = 0
        with open(file_name, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                total += float(row["Amount"])

        print(f"\n💰 Total Expense: ₹{total}")

    # OPTION 4: CATEGORY SUMMARY
    elif choice == "4":
        summary = {}
        with open(file_name, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                category = row["Category"]
                amount = float(row["Amount"])
                summary[category] = summary.get(category, 0) + amount

        print("\n----- CATEGORY-WISE SUMMARY -----")
        for category, amount in summary.items():
            print(f"{category}: ₹{amount}")

    # OPTION 5: EXIT
    elif choice == "5":
        print("\n👋 Exiting Expense Tracker. Thank you!")
        break

    else:
        print("❌ Invalid choice. Please try again.")
