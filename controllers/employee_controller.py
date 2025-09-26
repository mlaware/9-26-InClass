"""
Employee Controller for business logic and validation.
"""

from typing import List, Optional, Tuple
from models.employee import Employee
from models.department import Department
from data_access.employee_dao import EmployeeDAO
from data_access.department_dao import DepartmentDAO

class EmployeeController:
    """Controller for Employee business logic and operations."""
    
    def __init__(self, db_path: str = "employees.db"):
        self.employee_dao = EmployeeDAO(db_path)
        self.department_dao = DepartmentDAO(db_path)
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees."""
        return self.employee_dao.get_all_employees()
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID with validation."""
        if not isinstance(employee_id, int) or employee_id <= 0:
            raise ValueError("Employee ID must be a positive integer")
        return self.employee_dao.get_employee_by_id(employee_id)
    
    def create_employee(self, first_name: str, last_name: str, department: str, phone_number: str, salary: float, hire_date: str) -> Tuple[bool, str, Optional[int]]:
        """Create a new employee with validation."""
        try:
            # Validate first name
            if not first_name or not first_name.strip():
                return False, "First name cannot be empty", None
            if any(char.isdigit() for char in first_name):
                return False, "First name cannot contain digits", None
            
            # Validate last name
            if not last_name or not last_name.strip():
                return False, "Last name cannot be empty", None
            if any(char.isdigit() for char in last_name):
                return False, "Last name cannot contain digits", None
            
            # Validate department (3 uppercase letters)
            if not department or len(department) != 3 or not department.isupper() or not department.isalpha():
                return False, "Department must be exactly 3 uppercase letters (e.g., ENG)", None
            
            # Validate phone number (exactly 10 digits)
            if not phone_number or not phone_number.isdigit() or len(phone_number) != 10:
                return False, "Phone number must be exactly 10 digits", None
            
            # Validate salary
            if not isinstance(salary, (int, float)) or salary < 0:
                return False, "Salary must be a non-negative number", None
            
            # Validate hire date
            if not hire_date or not hire_date.strip():
                return False, "Hire date cannot be empty", None
            
            # Create employee
            employee = Employee(
                first_name=first_name.strip(),
                last_name=last_name.strip(),
                department=department.strip(),
                phone_number=phone_number.strip(),
                salary=float(salary),
                hire_date=hire_date.strip()
            )
            
            employee_id = self.employee_dao.create_employee(employee)
            return True, f"Employee created successfully with ID {employee_id}", employee_id
            
        except Exception as e:
            return False, f"Error creating employee: {str(e)}", None
    
    def update_employee(self, employee_id: int, first_name: str = None, last_name: str = None, 
                       department: str = None, phone_number: str = None, salary: float = None, 
                       hire_date: str = None) -> Tuple[bool, str]:
        """Update an existing employee with validation."""
        try:
            # Validate employee ID
            if not isinstance(employee_id, int) or employee_id <= 0:
                return False, "Employee ID must be a positive integer"
            
            # Get existing employee
            existing_employee = self.employee_dao.get_employee_by_id(employee_id)
            if not existing_employee:
                return False, f"Employee with ID {employee_id} does not exist"
            
            # Update fields if provided
            if first_name is not None:
                if not first_name.strip():
                    return False, "First name cannot be empty"
                if any(char.isdigit() for char in first_name):
                    return False, "First name cannot contain digits"
                existing_employee.first_name = first_name.strip()
            
            if last_name is not None:
                if not last_name.strip():
                    return False, "Last name cannot be empty"
                if any(char.isdigit() for char in last_name):
                    return False, "Last name cannot contain digits"
                existing_employee.last_name = last_name.strip()
            
            if department is not None:
                if not department or len(department) != 3 or not department.isupper() or not department.isalpha():
                    return False, "Department must be exactly 3 uppercase letters (e.g., ENG)"
                existing_employee.department = department.strip()
            
            if phone_number is not None:
                if not phone_number or not phone_number.isdigit() or len(phone_number) != 10:
                    return False, "Phone number must be exactly 10 digits"
                existing_employee.phone_number = phone_number.strip()
            
            if salary is not None:
                if not isinstance(salary, (int, float)) or salary < 0:
                    return False, "Salary must be a non-negative number"
                existing_employee.salary = float(salary)
            
            if hire_date is not None:
                if not hire_date.strip():
                    return False, "Hire date cannot be empty"
                existing_employee.hire_date = hire_date.strip()
            
            # Update employee
            success = self.employee_dao.update_employee(existing_employee)
            if success:
                return True, "Employee updated successfully"
            else:
                return False, "Failed to update employee"
                
        except Exception as e:
            return False, f"Error updating employee: {str(e)}"
    
    def delete_employee(self, employee_id: int) -> Tuple[bool, str]:
        """Delete an employee with validation."""
        try:
            if not isinstance(employee_id, int) or employee_id <= 0:
                return False, "Employee ID must be a positive integer"
            
            # Check if employee exists
            employee = self.employee_dao.get_employee_by_id(employee_id)
            if not employee:
                return False, f"Employee with ID {employee_id} does not exist"
            
            success = self.employee_dao.delete_employee(employee_id)
            if success:
                return True, f"Employee {employee.name} deleted successfully"
            else:
                return False, "Failed to delete employee"
                
        except Exception as e:
            return False, f"Error deleting employee: {str(e)}"
    
    def get_employees_by_department(self, department: str) -> List[Employee]:
        """Get employees by department with validation."""
        if not department or len(department) != 3 or not department.isupper() or not department.isalpha():
            raise ValueError("Department must be exactly 3 uppercase letters (e.g., ENG)")
        return self.employee_dao.get_employees_by_department(department)
    
    def search_employees_by_name(self, name_pattern: str) -> List[Employee]:
        """Search employees by name pattern."""
        if not name_pattern or not name_pattern.strip():
            raise ValueError("Search pattern cannot be empty")
        return self.employee_dao.search_employees_by_name(name_pattern.strip())
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments."""
        return self.department_dao.get_all_departments()
    
    def get_valid_departments(self) -> List[str]:
        """Get list of valid department codes."""
        return ["HR", "ENG", "SAL", "FIN", "MKT", "IT", "OPS"]
