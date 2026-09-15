import csv
import os
from collections import defaultdict
from datetime import datetime
import matplotlib.pyplot as plt


FILE_NAME = "expenses.csv"


# --------------------------------------------------
# 1. CREATE CSV FILE
# --------------------------------------------------

def create_file():
    """Create the CSV file if it does not already exist."""

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Description",
                "Category",
                "Amount"
            ])


# --------------------------------------------------
# 2. ADD EXPENSE
# --------------------------------------------------

def add_expense():
    """Take expense details and save them to the CSV file."""

    print("\n" + "-" * 55)
    print("ADD NEW EXPENSE")
    print("-" * 55)

    # Date
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")

    # Description
    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    # Category
    category = input(
        "Enter category (Food, Travel, Study, etc.): "
    ).strip()

    if not category:
        print("Category cannot be empty.")
        return

    # Amount
    while True:
        amount_input = input("Enter amount (₹): ").strip()

        try:
            amount = float(amount_input)

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    # Save expense
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            date,
            description,
            category.title(),
            amount
        ])

    print("\n✓ Expense added successfully!")


# --------------------------------------------------
# 3. READ EXPENSES
# --------------------------------------------------

def get_expenses():
    """Read all expenses from the CSV file."""

    expenses = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        # Check CSV structure
        if not reader.fieldnames:
            return expenses

        required_columns = [
            "Date",
            "Description",
            "Category",
            "Amount"
        ]

        if not all(column in reader.fieldnames for column in required_columns):
            print("\n⚠ Invalid CSV format.")
            print("Your CSV must contain:")
            print("Date,Description,Category,Amount")
            return expenses

        for row in reader:
            try:
                row["Amount"] = float(row["Amount"])
                expenses.append(row)
            except (ValueError, TypeError):
                continue

    return expenses


# --------------------------------------------------
# 4. VIEW EXPENSES
# --------------------------------------------------

def show_expenses():
    """Display all saved expenses."""

    expenses = get_expenses()

    print("\n" + "-" * 75)
    print("YOUR EXPENSES")
    print("-" * 75)

    if not expenses:
        print("No expenses found.")
        print("Choose 'Add Expense' from the main menu to add one.")
        return

    print(
        f"{'Date':<15}"
        f"{'Description':<25}"
        f"{'Category':<18}"
        f"{'Amount (₹)':>12}"
    )

    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['Date']:<15}"
            f"{expense['Description'][:24]:<25}"
            f"{expense['Category'][:17]:<18}"
            f"{expense['Amount']:>12.2f}"
        )

    print("-" * 75)
    print(f"Total Records: {len(expenses)}")


# --------------------------------------------------
# 5. GET BUDGET
# --------------------------------------------------

def get_budget():
    """Ask the user for a budget."""

    while True:
        budget_input = input(
            "\nEnter your budget for this analysis (₹): "
        ).strip()

        try:
            budget = float(budget_input)

            if budget <= 0:
                print("Budget must be greater than 0.")
            else:
                return budget

        except ValueError:
            print("Please enter a valid number.")


# --------------------------------------------------
# 6. ANALYZE EXPENSES
# --------------------------------------------------

def analyze_expenses():
    """Calculate expense statistics and show budget status."""

    expenses = get_expenses()

    if not expenses:
        print("\nNo expenses available for analysis.")
        print("Please add some expenses first.")
        return False

    # Basic calculations
    amounts = [
        expense["Amount"]
        for expense in expenses
    ]

    total = sum(amounts)
    count = len(amounts)
    average = total / count
    highest = max(amounts)

    # Highest expense details
    highest_expense = max(
        expenses,
        key=lambda expense: expense["Amount"]
    )

    # Category totals
    category_totals = defaultdict(float)

    for expense in expenses:
        category_totals[expense["Category"]] += expense["Amount"]

    # Top spending category
    top_category = max(
        category_totals,
        key=category_totals.get
    )

    top_category_amount = category_totals[top_category]

    top_category_percentage = (
        top_category_amount / total
    ) * 100

    # Get budget
    budget = get_budget()

    remaining = budget - total

    # --------------------------------------------------
    # DISPLAY SUMMARY
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("                EXPENSE SUMMARY")
    print("=" * 60)

    print(f"Total Spending       : ₹{total:,.2f}")
    print(f"Number of Expenses   : {count}")
    print(f"Average Expense      : ₹{average:,.2f}")
    print(f"Highest Expense      : ₹{highest:,.2f}")

    print("\nHighest Expense Details")
    print("-" * 60)

    print(f"Description : {highest_expense['Description']}")
    print(f"Category    : {highest_expense['Category']}")
    print(f"Date        : {highest_expense['Date']}")
    print(f"Amount      : ₹{highest_expense['Amount']:,.2f}")

    # --------------------------------------------------
    # CATEGORY ANALYSIS
    # --------------------------------------------------

    print("\nSpending by Category")
    print("-" * 60)

    for category, amount in sorted(
        category_totals.items(),
        key=lambda x: x[1],
        reverse=True
    ):

        percentage = (amount / total) * 100

        print(
            f"{category:<20}"
            f"₹{amount:>10,.2f} "
            f"({percentage:.1f}%)"
        )

    # --------------------------------------------------
    # BUDGET ANALYSIS
    # --------------------------------------------------

    print("\nBudget Status")
    print("-" * 60)

    print(f"Budget               : ₹{budget:,.2f}")
    print(f"Total Spending       : ₹{total:,.2f}")

    if total < budget:

        remaining = budget - total

        print(f"Remaining Budget     : ₹{remaining:,.2f}")

        percentage_used = (total / budget) * 100

        if percentage_used < 80:
            print("\n✓ You are comfortably within your budget.")

        else:
            print(
                "\n⚠ You are approaching your budget limit."
            )

    elif total == budget:

        print("Remaining Budget     : ₹0.00")
        print("\n⚠ You have reached your budget limit.")

    else:

        exceeded = total - budget

        print(f"Budget Exceeded By   : ₹{exceeded:,.2f}")

        print("\n🚨 BUDGET WARNING")
        print("You have exceeded your budget.")

    # --------------------------------------------------
    # AUTOMATIC SPENDING INSIGHT
    # --------------------------------------------------

    print("\n💡 Spending Insight")
    print("-" * 60)

    if top_category_percentage >= 50:

        print(
            f"Most of your spending is on {top_category} "
            f"({top_category_percentage:.1f}%)."
        )

        print(
            "This category may be worth reviewing if you "
            "want to reduce your expenses."
        )

    elif top_category_percentage >= 30:

        print(
            f"{top_category} is your largest spending category "
            f"at {top_category_percentage:.1f}% of total spending."
        )

    else:

        print(
            "Your spending is reasonably distributed across "
            "different categories."
        )

    print("=" * 60)

    return True


# --------------------------------------------------
# 7. CREATE CHARTS
# --------------------------------------------------

def create_charts():
    """Create three simple expense visualizations."""

    expenses = get_expenses()

    if not expenses:
        print("\nNo data available for charts.")
        return

    # --------------------------------------------------
    # CATEGORY TOTALS
    # --------------------------------------------------

    category_totals = defaultdict(float)

    for expense in expenses:
        category_totals[expense["Category"]] += expense["Amount"]

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    # --------------------------------------------------
    # CHART 1: SPENDING BY CATEGORY
    # --------------------------------------------------

    plt.figure(figsize=(8, 5))

    plt.bar(categories, amounts)

    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")

    plt.xticks(rotation=30)

    plt.tight_layout()
    plt.show()

    # --------------------------------------------------
    # MONTHLY TOTALS
    # --------------------------------------------------

    monthly_totals = defaultdict(float)

    for expense in expenses:

        month = expense["Date"][:7]

        monthly_totals[month] += expense["Amount"]

    months = sorted(monthly_totals.keys())

    monthly_amounts = [
        monthly_totals[month]
        for month in months
    ]

    # --------------------------------------------------
    # CHART 2: MONTHLY SPENDING TREND
    # --------------------------------------------------

    plt.figure(figsize=(8, 5))

    plt.plot(
        months,
        monthly_amounts,
        marker="o"
    )

    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")

    plt.xticks(rotation=30)

    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # --------------------------------------------------
    # CHART 3: EXPENSE DISTRIBUTION
    # --------------------------------------------------

    plt.figure(figsize=(7, 7))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution")

    plt.tight_layout()
    plt.show()


# --------------------------------------------------
# 8. MAIN MENU
# --------------------------------------------------

def main():

    create_file()

    while True:

        print("\n")
        print("=" * 55)
        print("          💰 SMART EXPENSE ANALYZER")
        print("=" * 55)

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Analyze & Visualize")
        print("4. Exit")

        print("=" * 55)

        choice = input(
            "Enter your choice (1-4): "
        ).strip()

        # --------------------------------------------------
        # OPTION 1
        # --------------------------------------------------

        if choice == "1":

            add_expense()

        # --------------------------------------------------
        # OPTION 2
        # --------------------------------------------------

        elif choice == "2":

            show_expenses()

        # --------------------------------------------------
        # OPTION 3
        # --------------------------------------------------

        elif choice == "3":

            analysis_available = analyze_expenses()

            if analysis_available:

                print("\nGenerating expense charts...")

                create_charts()

        # --------------------------------------------------
        # OPTION 4
        # --------------------------------------------------

        elif choice == "4":

            print("\nThank you for using Smart Expense Analyzer!")
            print("Goodbye! 👋")

            break

        # --------------------------------------------------
        # INVALID CHOICE
        # --------------------------------------------------

        else:

            print("\n⚠ Invalid choice.")
            print("Please enter a number from 1 to 4.")


# --------------------------------------------------
# RUN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":
    main()