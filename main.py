"""
Main application for the Employee Management System.
Console application with MVC architecture.
"""

import os
import sys
from controllers.employee_controller import EmployeeController
from views.employee_view import EmployeeView

class EmployeeManagementApp:
    """Main application class for the Employee Management System."""
    
    def __init__(self):
        self.controller = EmployeeController()
        self.view = EmployeeView()
        self.running = True
    
    def run(self):
        """Main application loop."""
        print("Welcome to the Employee Management System!")
        
        # Check if database exists
        if not os.path.exists("employees.db"):
            print("Error: Database file 'employees.db' not found!")
            print("Please make sure the database file is in the same directory as this application.")
            return
        
        while self.running:
            try:
                self.view.display_main_menu()
                choice = self.view.get_menu_choice()
                
                if choice == '1':
                    self.create_employee()
                elif choice == '2':
                    self.edit_employee()
                elif choice == '3':
                    self.delete_employee()
                elif choice == '4':
                    self.display_employees()
                elif choice == '5':
                    self.quit_application()
                
            except KeyboardInterrupt:
                print("\n\nApplication interrupted by user.")
                self.quit_application()
            except Exception as e:
                self.view.display_error_message(f"Unexpected error: {str(e)}")
                print("Please try again or contact support if the problem persists.")
    
    def create_employee(self):
        """Handle creating a new employee."""
        try:
            valid_departments = self.controller.get_valid_departments()
            self.view.display_departments(valid_departments)
            first_name, last_name, department, phone_number, salary, hire_date = self.view.get_employee_data(valid_departments)
            
            success, message, employee_id = self.controller.create_employee(first_name, last_name, department, phone_number, salary, hire_date)
            
            if success:
                self.view.display_success_message(message)
            else:
                self.view.display_error_message(message)
                
        except Exception as e:
            self.view.display_error_message(f"Error creating employee: {str(e)}")
    
    def edit_employee(self):
        """Handle editing an existing employee."""
        try:
            # First, show all employees so user can see available IDs
            employees = self.controller.get_all_employees()
            if not employees:
                self.view.display_error_message("No employees found to edit.")
                return
            
            print("\nCurrent employees:")
            self.view.display_employees(employees)
            
            employee_id = self.view.get_employee_id()
            employee = self.controller.get_employee_by_id(employee_id)
            
            if not employee:
                self.view.display_error_message(f"Employee with ID {employee_id} not found.")
                return
            
            valid_departments = self.controller.get_valid_departments()
            update_data = self.view.get_employee_update_data(employee, valid_departments)
            
            if not update_data:
                print("No changes made.")
                return
            
            # Update employee with provided data
            success, message = self.controller.update_employee(
                employee_id,
                update_data.get('first_name'),
                update_data.get('last_name'),
                update_data.get('department'),
                update_data.get('phone_number'),
                update_data.get('salary'),
                update_data.get('hire_date')
            )
            
            if success:
                self.view.display_success_message(message)
            else:
                self.view.display_error_message(message)
                
        except Exception as e:
            self.view.display_error_message(f"Error editing employee: {str(e)}")
    
    def delete_employee(self):
        """Handle deleting an employee."""
        try:
            # First, show all employees so user can see available IDs
            employees = self.controller.get_all_employees()
            if not employees:
                self.view.display_error_message("No employees found to delete.")
                return
            
            print("\nCurrent employees:")
            self.view.display_employees(employees)
            
            employee_id = self.view.get_employee_id()
            employee = self.controller.get_employee_by_id(employee_id)
            
            if not employee:
                self.view.display_error_message(f"Employee with ID {employee_id} not found.")
                return
            
            # Show employee details and confirm deletion
            self.view.display_employee_details(employee)
            
            if self.view.display_confirmation("Are you sure you want to delete this employee?"):
                success, message = self.controller.delete_employee(employee_id)
                
                if success:
                    self.view.display_success_message(message)
                else:
                    self.view.display_error_message(message)
            else:
                print("Deletion cancelled.")
                
        except Exception as e:
            self.view.display_error_message(f"Error deleting employee: {str(e)}")
    
    def display_employees(self):
        """Handle displaying employees."""
        try:
            employees = self.controller.get_all_employees()
            
            if not employees:
                print("\nNo employees found in the database.")
                return
            
            self.view.display_employees(employees)
            
            # Ask if user wants to search
            if self.view.display_confirmation("Would you like to search for specific employees?"):
                search_term = self.view.get_search_term()
                if search_term:
                    search_results = self.controller.search_employees_by_name(search_term)
                    self.view.display_search_results(search_results, search_term)
                
        except Exception as e:
            self.view.display_error_message(f"Error displaying employees: {str(e)}")
    
    def quit_application(self):
        """Handle application exit."""
        print("\nThank you for using the Employee Management System!")
        print("Goodbye!")
        self.running = False

def main():
    """Main entry point for the application."""
    try:
        app = EmployeeManagementApp()
        app.run()
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
