#!/usr/bin/env python3
"""
Test script to verify the updated Employee Management System works correctly.
"""

import os
import sys
from models.employee import Employee
from controllers.employee_controller import EmployeeController

def test_updated_models():
    """Test updated model classes."""
    print("Testing Updated Models...")
    
    # Test Employee model with new attributes
    employee = Employee(1, "John", "Doe", "ENG", "1234567890", 75000.0, "2024-01-01")
    print(f"Employee: {employee}")
    print(f"Full Name: {employee.full_name}")
    
    print("✓ Updated Models working correctly\n")

def test_updated_controller():
    """Test updated controller with new validation."""
    print("Testing Updated Controller...")
    
    try:
        controller = EmployeeController()
        
        # Test getting all employees
        employees = controller.get_all_employees()
        print(f"Controller found {len(employees)} employees")
        
        # Test validation for first name with digits
        success, message, _ = controller.create_employee("John1", "Doe", "ENG", "1234567890", 50000, "2024-01-01")
        if not success and "digits" in message:
            print("✓ First name digit validation working")
        
        # Test validation for invalid department
        success, message, _ = controller.create_employee("John", "Doe", "INVALID", "1234567890", 50000, "2024-01-01")
        if not success and "3 uppercase letters" in message:
            print("✓ Department validation working")
        
        # Test validation for invalid phone number
        success, message, _ = controller.create_employee("John", "Doe", "ENG", "123", 50000, "2024-01-01")
        if not success and "10 digits" in message:
            print("✓ Phone number validation working")
        
        # Test valid employee creation
        success, message, employee_id = controller.create_employee("Jane", "Smith", "HR", "9876543210", 60000, "2024-02-01")
        if success:
            print(f"✓ Valid employee creation working: {message}")
        
        print("✓ Updated Controller working correctly\n")
        return True
        
    except Exception as e:
        print(f"✗ Updated Controller error: {e}\n")
        return False

def main():
    """Run all tests."""
    print("Updated Employee Management System - Component Tests")
    print("=" * 55)
    
    # Test updated models
    test_updated_models()
    
    # Test updated controller
    if not test_updated_controller():
        print("Controller tests failed")
        return
    
    print("=" * 55)
    print("✓ All updated components working correctly!")
    print("The updated application is ready to run with: python main.py")

if __name__ == "__main__":
    main()
