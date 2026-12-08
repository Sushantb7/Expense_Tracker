
import datetime

print("Expense Tracker started")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expenses")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        expense = input("Enter expense amount: ")
        category = input("Enter expense category: ")
        expense_date = datetime.date.today().isoformat()

        with open("expenses.txt", "a+", encoding="utf-8") as file:
            file.seek(0)
            lines = file.readlines()
            expense_id = str(len(lines) + 1)

            file.write(expense_id + "," + expense + "," 
                       + category + "," + expense_date + "\n")

        print("Expense added successfully!")

    elif choice == "2":
        with open("expenses.txt", "r+", encoding="utf-8") as file:
            file.seek(0)
            expenses = file.read()

            if not expenses.strip():
                print("No expenses recorded yet.")
            else:
                print(f"{'ID':<6} {'Amount':<12} {'Category':<15} {'Date':<12}")

                for line in expenses.splitlines():
                    parts = line.split(",")

                    if len(parts) == 4:
                        expense_id, amount, category, expense_date = parts

                        print(f"{expense_id:<6} {amount:<12} {category:<15} {expense_date:<12}")
    elif choice == "3":
        delete_id = input("Enter the ID of the expense to delete: ")
        with open("expenses.txt", "r", encoding="utf-") as file:
            lines = file.readlines()
            remaining_lines = []
            for line in lines:
                if line.split(",")[0] != delete_id:
                    remaining_lines.append(line)
        with open("expenses.txt", "w", encoding="utf-8") as file:
            file.writelines(remaining_lines)
    elif choice == "4":
        with open("expenses.txt", "r", encoding="utf-8") as file:
            total = 0
            for line in file:
                parts = line.split(",")
                if len(parts) == 4:
                    amount = float(parts[1])
                    total += amount
        print("Total expenses: ", total)
    elif choice == "5":
        print("Exiting Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")