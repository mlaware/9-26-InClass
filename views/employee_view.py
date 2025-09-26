"""
Employee View for user interface and display.
"""

from typing import List, Optional
from models.employee import Employee
from models.department import Department

class EmployeeView:
    """View class for Employee user interface."""
    
    def display_main_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("    EMPLOYEE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Create New Employee")
        print("2. Edit Existing Employee")
        print("3. Delete Existing Employee")
        print("4. Display Employees")
        print("5. Quit")
        print("="*50)
    
    def get_menu_choice(self) -> str:
        """Get user's menu choice."""
        while True:
            choice = input("\nEnter your choice (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")
    
    def display_employees(self, employees: List[Employee]):
        """Display a list of employees."""
        if not employees:
            print("\nNo employees found.")
            return
        
        print(f"\n{'ID':<5} {'Name':<25} {'Department':<12} {'Phone':<12} {'Salary':<12} {'Hire Date':<12}")
        print("-" * 85)
        
        for employee in employees:
            salary_str = f"${employee.salary:,.2f}" if employee.salary else "N/A"
            phone_str = employee.phone_number if employee.phone_number else "N/A"
            print(f"{employee.id:<5} {employee.full_name:<25} {employee.department:<12} {phone_str:<12} {salary_str:<12} {employee.hire_date:<12}")
    
    def display_employee_details(self, employee: Employee):
        """Display detailed information about a single employee."""
        print(f"\nEmployee Details:")
        print("-" * 30)
        print(f"ID: {employee.id}")
        print(f"Name: {employee.full_name}")
        print(f"Department: {employee.department}")
        print(f"Phone: {employee.phone_number}")
        print(f"Salary: ${employee.salary:,.2f}" if employee.salary else "Salary: N/A")
        print(f"Hire Date: {employee.hire_date}")
    
    def get_employee_id(self) -> int:
        """Get employee ID from user."""
        while True:
            try:
                employee_id = int(input("Enter employee ID: ").strip())
                if employee_id > 0:
                    return employee_id
                else:
                    print("Employee ID must be a positive integer.")
            except ValueError:
                print("Please enter a valid integer for employee ID.")
    
    def get_employee_data(self, valid_departments: List[str]) -> tuple:
        """Get employee data from user for creation."""
        print("\nEnter employee information:")
        
        # Get first name
        while True:
            first_name = input("First Name: ").strip()
            if first_name and not any(char.isdigit() for char in first_name):
                break
            elif not first_name:
                print("First name cannot be empty.")
            else:
                print("First name cannot contain digits.")
        
        # Get last name
        while True:
            last_name = input("Last Name: ").strip()
            if last_name and not any(char.isdigit() for char in last_name):
                break
            elif not last_name:
                print("Last name cannot be empty.")
            else:
                print("Last name cannot contain digits.")
        
        # Get department
        print(f"\nAvailable departments: {', '.join(valid_departments)}")
        while True:
            department = input("Department (3 uppercase letters): ").strip().upper()
            if department in valid_departments:
                break
            else:
                print(f"Invalid department. Please choose from: {', '.join(valid_departments)}")
        
        # Get phone number
        while True:
            phone_number = input("Phone Number (10 digits): ").strip()
            if phone_number.isdigit() and len(phone_number) == 10:
                break
            else:
                print("Phone number must be exactly 10 digits.")
        
        # Get salary
        while True:
            try:
                salary = float(input("Salary: $").strip())
                if salary >= 0:
                    break
                else:
                    print("Salary must be a non-negative number.")
            except ValueError:
                print("Please enter a valid number for salary.")
        
        # Get hire date
        while True:
            hire_date = input("Hire Date (YYYY-MM-DD): ").strip()
            if hire_date:
                break
            print("Hire date cannot be empty.")
        
        return first_name, last_name, department, phone_number, salary, hire_date
    
    def get_employee_update_data(self, employee: Employee, valid_departments: List[str]) -> dict:
        """Get updated employee data from user."""
        print(f"\nUpdating employee: {employee.full_name}")
        print("Press Enter to keep current value, or enter new value:")
        
        update_data = {}
        
        # First Name
        current_first_name = employee.first_name
        while True:
            first_name_input = input(f"First Name [{current_first_name}]: ").strip()
            if not first_name_input:
                break
            if first_name_input and not any(char.isdigit() for char in first_name_input):
                update_data['first_name'] = first_name_input
                break
            elif not first_name_input:
                break
            else:
                print("First name cannot contain digits.")
        
        # Last Name
        current_last_name = employee.last_name
        while True:
            last_name_input = input(f"Last Name [{current_last_name}]: ").strip()
            if not last_name_input:
                break
            if last_name_input and not any(char.isdigit() for char in last_name_input):
                update_data['last_name'] = last_name_input
                break
            elif not last_name_input:
                break
            else:
                print("Last name cannot contain digits.")
        
        # Department
        current_department = employee.department
        print(f"\nAvailable departments: {', '.join(valid_departments)}")
        while True:
            dept_input = input(f"Department [{current_department}]: ").strip().upper()
            if not dept_input:
                break
            if dept_input in valid_departments:
                update_data['department'] = dept_input
                break
            else:
                print(f"Invalid department. Please choose from: {', '.join(valid_departments)}")
        
        # Phone Number
        current_phone = employee.phone_number
        while True:
            phone_input = input(f"Phone Number [{current_phone}]: ").strip()
            if not phone_input:
                break
            if phone_input.isdigit() and len(phone_input) == 10:
                update_data['phone_number'] = phone_input
                break
            else:
                print("Phone number must be exactly 10 digits.")
        
        # Salary
        current_salary = employee.salary
        while True:
            salary_input = input(f"Salary [${current_salary:,.2f}]: $").strip()
            if not salary_input:
                break
            try:
                salary = float(salary_input)
                if salary >= 0:
                    update_data['salary'] = salary
                    break
                else:
                    print("Salary must be a non-negative number.")
            except ValueError:
                print("Please enter a valid number for salary.")
        
        # Hire date
        current_hire_date = employee.hire_date
        hire_date_input = input(f"Hire Date [{current_hire_date}]: ").strip()
        if hire_date_input:
            update_data['hire_date'] = hire_date_input
        
        return update_data
    
    def display_success_message(self, message: str):
        """Display a success message."""
        print(f"\n✓ {message}")
    
    def display_error_message(self, message: str):
        """Display an error message."""
        print(f"\n✗ Error: {message}")
    
    def display_confirmation(self, message: str) -> bool:
        """Display a confirmation prompt and get user response."""
        while True:
            response = input(f"\n{message} (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")
    
    def display_departments(self, valid_departments: List[str]):
        """Display a list of valid departments."""
        print(f"\nAvailable Departments: {', '.join(valid_departments)}")
    
    def get_search_term(self) -> str:
        """Get search term from user."""
        return input("Enter search term (name): ").strip()
    
    def display_search_results(self, employees: List[Employee], search_term: str):
        """Display search results."""
        if employees:
            print(f"\nSearch results for '{search_term}':")
            self.display_employees(employees)
        else:
            print(f"\nNo employees found matching '{search_term}'.")
