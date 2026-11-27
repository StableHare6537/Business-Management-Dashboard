"""Business Management Dashboard - Final Delivery.

Author: Juan José Puente Spíndola


General description:
Register financial and operational data for different business periods,
store and recover the history in a text file, analyze results, and generate
a financial PDF report with Matplotlib.
"""

import os


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "business_history.txt")
REPORT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "financial_report.pdf")


def profit_margin(profit, sales):
    """Return profit as a percentage of sales; avoid division by zero."""
    if sales == 0:
        return 0
    return profit / sales * 100


def average_sales_per_order(sales, number_of_orders):
    """Return average sale value, or zero when there are no orders."""
    if number_of_orders == 0:
        return 0
    return sales / number_of_orders


def financial_status(sales, expenses):
    """Return a warning when a period spends more than it earns."""
    if expenses > sales:
        return "Financial warning"
    return "Financial situation OK"


def operational_status(pending_tasks, operational_problems):
    """Report operational problems before pending tasks."""
    if operational_problems > 0:
        return "Operational problems detected"
    if pending_tasks > 0:
        return "Pending tasks detected"
    return "Operations OK"


def read_number(message):
    """Read a non-negative whole number from the keyboard."""
    while True:
        try:
            value = int(input(message))
            if value >= 0:
                return value
            print("Please enter a number greater than or equal to 0.")
        except ValueError:
            print("Please enter a valid whole number.")


def save_data(period_names, history, filename):
    """Input: period_names (list), history (2D list), filename (path).
    Process: Overwrite the text file with pipe-separated records.
    Output: Saved file on disk, no return value.
    """
    with open(filename, "w", encoding="utf-8") as file:
        for i in range(len(history)):
            row = history[i]
            values = [period_names[i]]
            for number in row:
                values.append(str(number))
            file.write("|".join(values) + "\n")


def load_data(filename):
    """Input: filename (path to a saved text file).
    Process: Read and validate the name and five numeric fields per line.
    Output: Tuple of period names and history matrix.
    """
    period_names = []
    history = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")
                if len(data) != 6 or not data[0].strip():
                    if line.strip():
                        print("Skipped a line with an incorrect format.")
                    continue
                try:
                    row = [int(value) for value in data[1:]]
                    if any(number < 0 for number in row):
                        raise ValueError
                except ValueError:
                    print("Skipped a line with invalid numbers.")
                    continue
                period_names.append(data[0])
                history.append(row)
    except FileNotFoundError:
        print("No saved file found. Starting a new history.")
    return period_names, history


def show_history(period_names, history):
    """Display each stored period and its financial and operational status."""
    if not history:
        print("No periods saved yet.")
        return
    print("\n===== BUSINESS HISTORY =====")
    for i in range(len(history)):
        sales, expenses, orders, tasks, problems = history[i]
        profit = sales - expenses
        print("\nPeriod:", period_names[i])
        print("Sales:", sales)
        print("Expenses:", expenses)
        print("Orders:", orders)
        print("Pending tasks:", tasks)
        print("Operational problems:", problems)
        print("Profit:", profit)
        print("Profit margin:", round(profit_margin(profit, sales), 2), "%")
        print(financial_status(sales, expenses))
        print(operational_status(tasks, problems))


def calculate_summary(period_names, history):
    """Input: period_names (list) and history (2D list).
    Process: Accumulate totals, compute averages, and find best/worst periods.
    Output: Dictionary of summary values, or None for empty history.
    """
    if not history:
        return None

    total_sales = 0
    total_expenses = 0
    total_orders = 0
    total_tasks = 0
    total_problems = 0
    profits = []
    loss_periods = []

    for i in range(len(history)):
        sales, expenses, orders, tasks, problems = history[i]
        total_sales += sales
        total_expenses += expenses
        total_orders += orders
        total_tasks += tasks
        total_problems += problems
        profit = sales - expenses
        profits.append(profit)
        if profit < 0:
            loss_periods.append(period_names[i])

    highest_profit = max(profits)
    lowest_profit = min(profits)
    best_index = profits.index(highest_profit)
    worst_index = profits.index(lowest_profit)
    total_profit = total_sales - total_expenses

    return {
        "periods": len(history),
        "sales": total_sales,
        "expenses": total_expenses,
        "orders": total_orders,
        "profit": total_profit,
        "margin": profit_margin(total_profit, total_sales),
        "average_sales": total_sales / len(history),
        "average_order": average_sales_per_order(total_sales, total_orders),
        "tasks": total_tasks,
        "problems": total_problems,
        "profits": profits,
        "best_period": period_names[best_index],
        "best_profit": highest_profit,
        "worst_period": period_names[worst_index],
        "worst_profit": lowest_profit,
        "loss_periods": loss_periods,
    }


def analyze_history(period_names, history):
    """Print summary indicators calculated from multiple periods."""
    summary = calculate_summary(period_names, history)
    if summary is None:
        print("No information to analyze.")
        return
    print("\n===== BUSINESS FINANCIAL SUMMARY =====")
    print("Periods analyzed:", summary["periods"])
    print("Total sales:", summary["sales"])
    print("Total expenses:", summary["expenses"])
    print("Total profit:", summary["profit"])
    print("Average sales per period:", round(summary["average_sales"], 2))
    print("Average sales per order:", round(summary["average_order"], 2))
    print("Overall profit margin:", round(summary["margin"], 2), "%")
    print("Total pending tasks:", summary["tasks"])
    print("Total operational problems:", summary["problems"])
    print("Best period:", summary["best_period"],
          "with profit:", summary["best_profit"])
    print("Worst period:", summary["worst_period"],
          "with profit:", summary["worst_profit"])
    print("Periods with losses:", summary["loss_periods"] or "None")


def register_period(period_names, history, filename):
    """Input: period_names, history, filename, and keyboard entries.
    Process: Validate a period and numbers, update or append, then save.
    Output: Modified history and text file, terminal confirmation.
    """
    while True:
        period = input("Period name (example: January 2027): ").strip().title()
        if period and "|" not in period and "\n" not in period:
            break
        print("Enter a valid period name without the | symbol.")

    existing = [i for i, name in enumerate(period_names)
                if name.casefold() == period.casefold()]
    if existing:
        print("This period is already saved.")
        decision = input("Update its information? (yes/no): ").strip().lower()
        if decision != "yes":
            print("No changes were made.")
            return
        # Older Delivery 4 data can already contain repeated names.
        # Only update the first matching record; do not silently delete data.
        if len(existing) > 1:
            print("Note: older history contains duplicate period names.")
            print("The first matching record will be updated.")

    sales = read_number("Sales: ")
    expenses = read_number("Expenses: ")
    orders = read_number("Number of orders: ")
    tasks = read_number("Pending tasks: ")
    problems = read_number("Operational problems: ")
    row = [sales, expenses, orders, tasks, problems]

    if existing:
        history[existing[0]] = row
    else:
        period_names.append(period)
        history.append(row)
    save_data(period_names, history, filename)
    print("Period saved successfully.")
    print("Profit:", sales - expenses)
    print(financial_status(sales, expenses))
    print(operational_status(tasks, problems))


def generate_report(period_names, history, filename):
    """Input: period_names (list), history (2D list), filename (PDF path).
    Process: Calculate metrics and creates charts/table using Matplotlib.
    Output: Saved two-page PDF and True, or False on failure.
    """
    summary = calculate_summary(period_names, history)
    if summary is None:
        print("Add at least one period before generating a report.")
        return False

    try:
        import matplotlib.pyplot as plt
        from matplotlib.backends.backend_pdf import PdfPages
    except ImportError:
        print(
            "Matplotlib is not installed. "
            "Run: python -m pip install matplotlib"
        )
        return False

    sales = [row[0] for row in history]
    expenses = [row[1] for row in history]
    tasks = [row[3] for row in history]
    problems = [row[4] for row in history]
    positions = list(range(len(period_names)))
    axis_labels = [name if len(name) <= 16 else name[:13] + "..."
                   for name in period_names]

    try:
        with PdfPages(filename) as pdf:
            # Page 1: financial summary and comparisons.
            fig, axes = plt.subplots(2, 1, figsize=(11.7, 8.3))
            fig.suptitle("BUSINESS MANAGEMENT DASHBOARD\nFinancial Report",
                         fontsize=18, fontweight="bold", y=0.97)
            summary_text = (
                f"Periods: {summary['periods']}     "
                f"Sales: MXN {summary['sales']:,.2f}     "
                f"Expenses: MXN {summary['expenses']:,.2f}\n"
                f"Profit: MXN {summary['profit']:,.2f}     "
                f"Margin: {summary['margin']:.2f}%     "
                f"Average order: MXN {summary['average_order']:,.2f}\n"
                f"Best period: {summary['best_period']}     "
                f"Loss periods: {', '.join(summary['loss_periods']) or 'None'}"
            )
            fig.text(0.09, 0.845, summary_text, fontsize=10, va="top",
                     linespacing=1.6)

            width = 0.38
            axes[0].bar([x - width / 2 for x in positions], sales,
                        width, label="Sales")
            axes[0].bar([x + width / 2 for x in positions], expenses,
                        width, label="Expenses")
            axes[0].set_title("Sales vs. Expenses by Period")
            axes[0].set_ylabel("Amount (MXN)")
            axes[0].set_xticks(positions, axis_labels, rotation=20, ha="right")
            axes[0].legend()
            axes[0].grid(axis="y", alpha=0.25)
            axes[0].set_axisbelow(True)

            axes[1].plot(
                positions, summary["profits"], marker="o", linewidth=2
            )
            axes[1].axhline(0, linewidth=1, color="gray")
            axes[1].set_title("Profit Trend")
            axes[1].set_ylabel("Profit (MXN)")
            axes[1].set_xticks(positions, axis_labels, rotation=20, ha="right")
            axes[1].grid(axis="y", alpha=0.25)
            fig.subplots_adjust(top=0.74, bottom=0.10, hspace=0.55,
                                left=0.09, right=0.95)
            pdf.savefig(fig)
            plt.close(fig)

            # Page 2: operations and a per-period numeric table.
            fig, axes = plt.subplots(2, 1, figsize=(11.7, 8.3))
            fig.suptitle("Operational Performance and Period Details",
                         fontsize=17, fontweight="bold", y=0.97)
            width = 0.38
            axes[0].bar([x - width / 2 for x in positions], tasks,
                        width, label="Pending tasks")
            axes[0].bar([x + width / 2 for x in positions], problems,
                        width, label="Operational problems")
            axes[0].set_title("Operational Indicators")
            axes[0].set_xticks(positions, axis_labels, rotation=20, ha="right")
            axes[0].legend()
            axes[0].grid(axis="y", alpha=0.25)
            axes[0].set_axisbelow(True)

            axes[1].axis("off")
            table_rows = []
            for i in range(len(history)):
                row = history[i]
                table_rows.append([period_names[i][:16],
                                   f"{row[0]:,}", f"{row[1]:,}",
                                   f"{summary['profits'][i]:,}", str(row[2])])
            # Avoid overflowing the page when many periods are registered.
            if len(table_rows) > 12:
                table_rows = table_rows[:12]
                fig.text(0.09, 0.07,
                         "Table displays the first 12 periods; "
                         "charts include all.",
                         fontsize=9)
            table = axes[1].table(
                cellText=table_rows,
                colLabels=["Period", "Sales", "Expenses", "Profit", "Orders"],
                loc="upper center", cellLoc="center")
            table.auto_set_font_size(False)
            table.set_fontsize(9)
            table.scale(1, 1.5)
            axes[1].set_title("Registered Periods", pad=14)
            fig.text(0.09, 0.04,
                     f"Pending tasks: {summary['tasks']}  |  "
                     f"Operational problems: {summary['problems']}",
                     fontsize=10)
            fig.subplots_adjust(top=0.88, bottom=0.12, hspace=0.55,
                                left=0.09, right=0.95)
            pdf.savefig(fig)
            plt.close(fig)
    except OSError as error:
        print("Could not save the PDF:", error)
        return False

    print("Financial report created:", filename)
    return True


def main():
    """Show a menu until the user chooses to exit."""
    period_names, history = load_data(DATA_FILE)
    while True:
        print("\n= BUSINESS MANAGEMENT DASHBOARD =")
        print("1. Register or update a period")
        print("2. View business history")
        print("3. Analyze financial results")
        print("4. Generate PDF financial report")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            register_period(period_names, history, DATA_FILE)
        elif choice == "2":
            show_history(period_names, history)
        elif choice == "3":
            analyze_history(period_names, history)
        elif choice == "4":
            generate_report(period_names, history, REPORT_FILE)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
