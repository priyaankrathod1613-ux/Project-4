summary = {}

def input_data():
    """Input 1D or 2D list from user."""
    global data, choice_type

    print("1. 1D Array")
    print("2. 2D Array")
    choice_type = input("Enter choice: ")

    if choice_type == "1":
        data = list(map(int, input("Enter values: ").split()))

    elif choice_type == "2":
        data = []
        n = int(input("Enter number of rows: "))

        for i in range(n):
            row = list(map(int, input("Enter row: ").split()))
            data.append(row)

    print("Data stored successfully!")

def flatten():
    """Convert nested list into a single list."""
    if choice_type == "2":
        return [x for row in data for x in row]
    return data

def data_summary(*args, **kwargs):
    """Display dataset summary using built-in functions."""
    print("Total Elements:", len(args))
    print("Minimum:", min(args))
    print("Maximum:", max(args))
    print("Sum:", sum(args))
    print("Average:", sum(args) / len(args))

    for key, value in kwargs.items():
        print(key, ":", value)

def factorial(n):
    """Calculate factorial using recursion."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def filter_data(values, limit):
    """Filter values using lambda and filter."""
    return list(filter(lambda x: x >= limit, values))

def double_data(values):
    """Double values using lambda and map."""
    return list(map(lambda x: x * 2, values))

def sort_data():
    """Sort 1D and 2D lists."""
    if choice_type == "1":
        data.sort()
        print("Sorted Data:", data)

    else:
        new_data = sorted(data, key=lambda x: x[0])
        print("Sorted 2D Data:", new_data)

def statistics(values):
    """Return minimum, maximum and average."""
    return min(values), max(values), sum(values) / len(values)

def update_summary(values):
    """Update global dataset summary."""
    global summary
    summary = {"Total": len(values), "Average": sum(values) / len(values)}

data = []
choice_type = "1"


def main():
    """Main menu of Functional Treat project."""

    print("Welcome to the Data Analyzer and Transformer Program")

    while True:
        print("\nMain Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")

        choice = input("Please enter your choice: ")

        if choice == "1":
            input_data()

        elif choice == "2":
            if len(data) > 0:
                values = flatten()
                update_summary(values)
                data_summary(*values, **summary)
            else:
                print("Please input data first.")

        elif choice == "3":
            n = int(input("Enter a number: "))
            print("Factorial:", factorial(n))

        elif choice == "4":
            if len(data) > 0:
                limit = int(input("Enter threshold: "))
                print("Filtered Data:", filter_data(flatten(), limit))
                print("Doubled Data:", double_data(flatten()))
            else:
                print("Please input data first.")

        elif choice == "5":
            if len(data) > 0:
                sort_data()
            else:
                print("Please input data first.")

        elif choice == "6":
            if len(data) > 0:
                minimum, maximum, average = statistics(flatten())
                print("Minimum:", minimum)
                print("Maximum:", maximum)
                print("Average:", round(average, 2))
            else:
                print("Please input data first.")

        elif choice == "7":
            print("Thank you for using the program. Goodbye!")
            break

        else:
            print("Invalid choice!")


main()