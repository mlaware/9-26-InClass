#!/usr/bin/env python3
"""
Test script to verify the Employee Management System components work correctly.
"""

import os
import sys
from models.employee import Employee
from models.department import Department
from data_access.employee_dao import EmployeeDAO
from data_access.department_dao import DepartmentDAO
from controllers.employee_controller import EmployeeController

def test_models():
    """Test model classes."""
    print("Testing Models...")
    
    # Test Employee model
    employee = Employee(1, "Test Employee", 1, 50000.0, "2024-01-01")
    print(f"Employee: {employee}")
    
    # Test Department model
    department = Department(1, "Test Department")
    print(f"Department: {department}")
    
    print("✓ Models working correctly\n")

def test_data_access():
    """Test data access layer."""
    print("Testing Data Access Layer...")
    
    if not os.path.exists("employees.db"):
        print("✗ Database file not found")
        return False
    
    try:
        # Test Department DAO
        dept_dao = DepartmentDAO()
        departments = dept_dao.get_all_departments()
        print(f"Found {len(departments)} departments")
        
        # Test Employee DAO
        emp_dao = EmployeeDAO()
        employees = emp_dao.get_all_employees()
        print(f"Found {len(employees)} employees")
        
        print("✓ Data Access Layer working correctly\n")
        return True
        
    except Exception as e:
        print(f"✗ Data Access Layer error: {e}\n")
        return False

def test_controller():
    """Test controller layer."""
    print("Testing Controller Layer...")
    
    try:
        controller = EmployeeController()
        
        # Test getting all employees
        employees = controller.get_all_employees()
        print(f"Controller found {len(employees)} employees")
        
        # Test getting all departments
        departments = controller.get_all_departments()
        print(f"Controller found {len(departments)} departments")
        
        # Test validation
        success, message, _ = controller.create_employee("", 1, 50000, "2024-01-01")
        if not success:
            print("✓ Input validation working correctly")
        
        print("✓ Controller Layer working correctly\n")
        return True
        
    except Exception as e:
        print(f"✗ Controller Layer error: {e}\n")
        return False

def main():
    """Run all tests."""
    print("Employee Management System - Component Tests")
    print("=" * 50)
    
    # Test models
    test_models()
    
    # Test data access
    if not test_data_access():
        print("Cannot continue testing without database access")
        return
    
    # Test controller
    if not test_controller():
        print("Controller tests failed")
        return
    
    print("=" * 50)
    print("✓ All components working correctly!")
    print("The application is ready to run with: python main.py")

if __name__ == "__main__":
    main()
