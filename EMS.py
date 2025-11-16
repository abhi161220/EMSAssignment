
def main_menu():
    while True:

        print("1. Add employee ")
        print("2. View employees ")
        print("3. Search an employee ")
        print("4. Exit ")
        choice = input("Enter the choice : ")
        if choice == '1':
            print("Add Employee : ")
            addEmployee()
        elif choice == '2':
            print("View Employee : ")
            viewEmployee()
        elif choice == '3':
            print("Search for employee : ")
            searchEmployee()
        elif choice == '4':
            print("Exit")
            break;
        else:
            print("Invalid choice!!!")


# def display_employee(self):
#         print(f"ID: {self.employee_id}, Name: {self.name}, Position: {self.department}")


employees = {}


def addEmployee():
    empid = input("Enter the employee ID : ")
    if empid in employees:
        print("Data already exists.")
        return

    name = input("Enter your name : ")
    age = input("Enter your age : ")
    department = input("Enter your department : ")
    salary = input("Enter your salary : ")
    employees[empid] = {"name": name, "department": department, "salary": salary}
    print("Data inserted successfully.")


def viewEmployee():
    if not employees:
        print("No employees in the system.")
        return
    print("\n--- All Employees ---")
    for emp_id, data in employees.items():
        print(f"ID:{emp_id}")
        print(f"name: {data['name']}")
        print(f"department: {data['department']}")
        print("---------------------\n")


def searchEmployee():
    emp_id = input("Enter the id of an employee : ")
    if emp_id in employees:
        emp = employees[emp_id]
        print(f"ID: {emp_id}")
        print(f"name: {emp['name']}")
        print(f"department: {emp['department']}")
    else:
        print("Employee not found")


if __name__ == "__main__":
    main_menu()