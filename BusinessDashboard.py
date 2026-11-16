def profit_margin(profit, sales):
    """What the function profit_margin do is that is takes the values from profit and sales
       and it divides profit between sales and multiply for 100."""
    if sales == 0:
        return 0
    return profit / sales * 100


def average_sales_per_order(Sales, number_of_orders):
    """ DEF average_sales_per_order do is that takes the value from sales and the number of orders and it says,
if the number of orders  is equal to 0 return 0, if not divide sales between the number of orders."""
    if number_of_orders == 0:
        return 0
    return Sales / number_of_orders


def financial_status(Sales, Expenses):
    """DEF financial_status do is that if the expenses are greater than the sales,
return financial warning because this is not positive for the bussiness.
Meanwhile, if the sales are greater than the expenses, return financial situtation OK."""
    if Expenses > Sales:
        return "Financial warning"
    return "Financial situation OK"


def operational_status(pending_tasks, operational_problems):
    """I added a new function called operatinal_status which use a conditional that says if operational_problems is greater
       than 0 return "operational problems detected".
       Also we do the same for tasks and if there is no operational problem or pending task return all OK."""
    if operational_problems > 0:
        return "Operational problems detected"
    elif pending_tasks > 0:
        return "Pending tasks detected"
    else:
        return "Operations OK"


def read_number(message):
    """Ask for a no negative whole number and try again if it is invalid."""
    while True:
        try:
            number = int(input(message))
            if number >= 0:
                return number
            print("Please enter a number greater than or equal to 0.")
        except ValueError:
            print("Please enter a valid whole number.")


def save_data(period_names, history, filename):
    """Save every period and its five values in a text file."""
    with open(filename, "w", encoding="utf-8") as file:
        for i in range(len(history)):
            row = history[i]
            line = (period_names[i] + "|" + str(row[0]) + "|" +
                    str(row[1]) + "|" + str(row[2]) + "|" +
                    str(row[3]) + "|" + str(row[4]) + "\n")
            file.write(line)


def load_data(filename):
    """Read saved periods and rebuild the history matrix."""
    period_names = []
    history = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")
                if len(data) == 6:
                    try:
                        row = []
                        for value in data[1:]:
                            number = int(value)
                            if number < 0:
                                raise ValueError
                            row.append(number)
                        period_names.append(data[0])
                        history.append(row)
                    except ValueError:
                        print("Skipped a line with invalid numbers.")
                elif line.strip():
                    print("Skipped a line with an incorrect format.")
    except FileNotFoundError:
        print("No saved file found. Starting a new history.")
    return period_names, history


def show_history(period_names, history):
    """This function shows the information of all the periods saved in the matrix."""
    print("\nBUSINESS HISTORY")
    if len(history) == 0:
        print("No periods saved yet.")
        return

    for i in range(len(history)):
        row = history[i]
        profit = row[0] - row[1]
        print("\nPeriod:", period_names[i])
        print("Sales:", row[0])
        print("Expenses:", row[1])
        print("Orders:", row[2])
        print("Pending tasks:", row[3])
        print("Operational problems:", row[4])
        print("Profit:", profit)
        print("Profit margin:", round(profit_margin(profit, row[0]), 2), "%")
        print(financial_status(row[0], row[1]))
        print(operational_status(row[3], row[4]))


def analyze_history(period_names, history):
    """Analyze the matrix to compare results from different periods."""
    if len(history) == 0:
        print("No information to analyze.")
        return

    total_sales = 0
    total_expenses = 0
    total_orders = 0
    total_pending_tasks = 0
    total_problems = 0
    best_profit = None
    best_index = 0
    loss_periods = []

    for i in range(len(history)):
        row = history[i]
        total_sales += row[0]
        total_expenses += row[1]
        total_orders += row[2]
        total_pending_tasks += row[3]
        total_problems += row[4]
        profit = row[0] - row[1]

        if best_profit is None or profit > best_profit:
            best_profit = profit
            best_index = i
        if profit < 0:
            loss_periods.append(period_names[i])

    total_profit = total_sales - total_expenses
    print("\nBUSINESS FINANCIAL SUMMARY")
    print("Periods analyzed:", len(history))
    print("Total sales:", total_sales)
    print("Total expenses:", total_expenses)
    print("Total profit:", total_profit)
    print("Average sales per period:", round(total_sales / len(history), 2))
    print("Average sales per order:", round(average_sales_per_order(total_sales, total_orders), 2))
    print("Overall profit margin:", round(profit_margin(total_profit, total_sales), 2), "%")
    print("Total pending tasks:", total_pending_tasks)
    print("Total operational problems:", total_problems)
    print("Best period:", period_names[best_index], "with profit:", best_profit)
    print("Periods with losses:", loss_periods if loss_periods else "None")


def main():
    filename = "business_historial.txt"
    period_names, history = load_data(filename)

    while True:
        period = input("Period name: ").strip().title()
        while period == "" or "|" in period or "\n" in period:
            print("Enter a period name without the | symbol.")
            period = input("Period name: ").strip().title()

        Sales = read_number("sales: ")
        Expenses = read_number("expenses: ")
        number_of_orders = read_number("number_of_sales: ")
        pending_tasks = read_number("pending_tasks: ")
        operational_problems = read_number("operational_problems: ")

        profit = Sales - Expenses
        print("\nProfit:", profit)
        print("Profit margin:", round(profit_margin(profit, Sales), 2), "%")
        print("Average sales per order:", round(average_sales_per_order(Sales, number_of_orders), 2))
        print(financial_status(Sales, Expenses))
        print(operational_status(pending_tasks, operational_problems))

        period_names.append(period)
        row = [Sales, Expenses, number_of_orders, pending_tasks, operational_problems]
        history.append(row)
        save_data(period_names, history, filename)
        print("Period saved in", filename)

        again = input("Do you want to analyze another period? yes/no: ").strip().lower()
        if again != "yes":
            break

    show_history(period_names, history)
    analyze_history(period_names, history)


if __name__ == "__main__":
    main()
