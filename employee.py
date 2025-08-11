# Step 1: Initialize the dictionary to store employee data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Priya', 'age': 32, 'department': 'Engineering', 'salary': 75000},
    103: {'name': 'Rahul', 'age': 22, 'department': 'Marketing', 'salary': 45000}
}

def add_employee():
    """
    Prompts the user for new employee details, validates the employee ID,
    and adds the employee to the dictionary.
    """
    print("\n--- Add New Employee ---")
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id in employees:
                print("Error: Employee ID already exists. Please enter a unique ID.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a numerical ID.")

    name = input("Enter Employee Name: ")
    
    while True:
        try:
            age = int(input("Enter Employee Age: "))
            break
        except ValueError:
            print("Invalid input. Please enter a numerical age.")

    department = input("Enter Department: ")

    while True:
        try:
            salary = float(input("Enter Monthly Salary: "))
            break
        except ValueError:
            print("Invalid input. Please enter a numerical salary.")

    # Store the new employee data
    employees[emp_id] = {
        'name': name,
        'age': age,
        'department': department,
        'salary': salary
    }
    print(f"\nSuccess! Employee '{name}' (ID: {emp_id}) has been added.")

def view_employees():
    """
    Displays all employees in a formatted table.
    """
    print("\n--- All Employees ---")
    if not employees:
        print("No employees available.")
        return

    # Print table header
    print(f"{'ID':<5} | {'Name':<20} | {'Age':<5} | {'Department':<15} | {'Salary':<10}")
    print("-" * 65)

    # Print each employee's details
    for emp_id, details in employees.items():
        print(f"{emp_id:<5} | {details['name']:<20} | {details['age']:<5} | {details['department']:<15} | {details['salary']:<10.2f}")

def search_employee():
    """
    Prompts for an employee ID and displays the employee's details if found.
    """
    print("\n--- Search for an Employee ---")
    try:
        emp_id = int(input("Enter the Employee ID to search for: "))
        employee = employees.get(emp_id)

        if employee:
            print("\n--- Employee Found ---")
            print(f"ID:         {emp_id}")
            print(f"Name:       {employee['name']}")
            print(f"Age:        {employee['age']}")
            print(f"Department: {employee['department']}")
            print(f"Salary:     {employee['salary']:.2f}")
        else:
            print("\nEmployee not found.")
    except ValueError:
        print("Invalid input. Please enter a numerical ID.")

def main_menu():
    """
    Displays the main menu and handles user input to navigate the program.
    """
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        print("======================================")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    # Start the application by calling the main menu
    main_menu()
