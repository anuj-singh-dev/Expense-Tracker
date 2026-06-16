# Expense Tracker

expenses= []


def add_expense():
    category = input('Enter The Category:')
    amount = int(input("Enter Ther Amount:"))

    expense = {
        "Category": category,
        "amount": amount
    }
    expenses.append(expense)
    print("Expense added sucessfully")

def view_expense():
    if len(expenses) == 0:
        print("No expense record found")

    else:
        for expense in expenses:
            print(
                f"Category:{expense['Category']},"
                f"Amount:{expense['amount']}")
            
def total_expense():
    total = 0
    
    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expense {total}")

def category_wise_expense():

    category_total = {}

    for expense in expenses:

        category = expense['Category']
        amount = expense['amount']

        if category in category_total:
            category_total[category] += amount
        else:
            category_total[category] = amount

    for category, total in category_total.items():
        print(f"{category}:{total}")



while True:
    
    print("-->Expense Tracker<--")
    print("1. Add Expense")
    print("2. View  Expense")
    print("3. Total Expense")
    print("4. Category-wise Expense")
    print("5. Exit")

    choice = input("Enter Your Choice: \n")

    if choice == "1":
        add_expense()
        input("Press any key to exit....")

    elif choice == "2":
        view_expense()
        input("Press any key to exit....")

    elif choice == "3":
        total_expense()
        input("Press any key to exit....")

    elif choice == "4":
        category_wise_expense()
        input("Press any key to exit....")

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")
