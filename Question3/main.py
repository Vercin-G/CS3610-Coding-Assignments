from employee import Employee
from department import Department

class Client:

    def run(self):

        # Create employees
        alice = Employee("Alice", 60000)
        bob = Employee("Bob", 55000)
        charlie = Employee("Charlie", 75000)
        david = Employee("David", 85000)

        # Create departments
        company = Department("Company")
        engineering = Department("Engineering")
        finance = Department("Finance")
        software = Department("Software Team")

        # Build the organizational tree
        software.add(charlie)
        software.add(david)

        engineering.add(alice)
        engineering.add(software)

        finance.add(bob)

        company.add(engineering)
        company.add(finance)

        # Calculate salaries
        print("--- Total Salaries ---")

        print(f"Software: ${software.getTotalSalary():,.2f}")
        print(f"Engineering: ${engineering.getTotalSalary():,.2f}")
        print(f"Finance: ${finance.getTotalSalary():,.2f}")
        print(f"Company: ${company.getTotalSalary():,.2f}")

        # Assign tasks
        print("\n--- Individual Task ---")
        alice.doOperation("Review documentation")

        print("\n--- Company Task ---")
        company.doOperation("Prepare annual report")

app = Client()
app.run()