#!/usr/bin/env python3
"""
Demo script showing the Employee Management System functionality.
"""

from controllers.employee_controller import EmployeeController
from views.employee_view import EmployeeView

def demo():
    """Demonstrate the application functionality."""
    print("Employee Management System - Demo")
    print("=" * 40)
    
    controller = EmployeeController()
    view = EmployeeView()
    
    # Show current employees
    print("\n1. Current Employees:")
    employees = controller.get_all_employees()
    departments = controller.get_all_departments()
    view.display_employees(employees, departments)
    
    # Show departments
    print("\n2. Available Departments:")
    view.display_departments(departments)
    
    # Demo search functionality
    print("\n3. Search Demo - Finding employees with 'John':")
    search_results = controller.search_employees_by_name("John")
    view.display_search_results(search_results, "John")
    
    # Demo getting employee by ID
    print("\n4. Getting Employee by ID (ID: 1):")
    employee = controller.get_employee_by_id(1)
    if employee:
        dept = next((d for d in departments if d.id == employee.department_id), None)
        view.display_employee_details(employee, dept)
    
    print("\n" + "=" * 40)
    print("Demo completed! Run 'python main.py' to use the full application.")

if __name__ == "__main__":
    demo()
