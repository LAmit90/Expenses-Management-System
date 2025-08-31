from pymongo import MongoClient
from datetime import datetime

# Mongo connection
client = MongoClient('mongodb://localhost:27017/')
db = client['expenses_db']
expenses_collection = db['expenses']


def get_valid_amount():
    while True:
        amount = input("Enter expense amount: ")
        valid_amount = validate_amount(amount)
        if valid_amount is not None:
            return valid_amount

        print("Enter amount more than 0 ")


def validate_amount(expense_amount):
    try:
        amount = float(expense_amount)
        if 0 < amount:
            return amount
        else:
            return None
    except ValueError:
        return None


def get_valid_category():
    categories = ['Food', 'Transport', 'Entertainment', 'Bills', 'Others']
    print("\nAvailable categories:")
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")

    while True:
        category = input("\nEnter category number: ")
        try:
            index = int(category) - 1
            if 0 <= index < len(categories):
                return categories[index]
            print("Please select a valid category number")
        except ValueError:
            print("Please enter a valid number")


def store_expenses(amount, category):
    expenses = {
        'amount': amount,
        'category': category,
        'date': datetime.now()
    }
    return expenses_collection.insert_one(expenses)


def view_expenses():
    expenses = expenses_collection.find()
    print("\nAll Expenses:")
    for expense in expenses:
        print(f"Amount: ${expense['amount']:.2f} | "
              f"Category: {expense['category']} |"
              f"Date: {expense['date'].strftime('%Y-%m-%d %H:%M')}")


def main():
    while True:
        print("\n====Expense Manager====")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Exit")

        choice = input("\n Select an option:")

        if choice == "1":
            expense_amount = get_valid_amount()
            expense_category = get_valid_category()
            store_expenses(expense_amount, expense_category)
            print("Expense stored successfully!")

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
