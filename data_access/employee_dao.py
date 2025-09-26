"""
Data Access Object for Employee operations.
"""

from typing import List, Optional
from models.employee import Employee
from .database_connection import DatabaseConnection

class EmployeeDAO:
    """Data Access Object for Employee database operations."""
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
    
    def get_all_employees(self) -> List[Employee]:
        """Retrieve all employees from the database."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM employees ORDER BY id")
            rows = cursor.fetchall()
            return [Employee.from_dict(dict(row)) for row in rows]
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Retrieve an employee by ID."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM employees WHERE id = ?", (employee_id,))
            row = cursor.fetchone()
            return Employee.from_dict(dict(row)) if row else None
    
    def create_employee(self, employee: Employee) -> int:
        """Create a new employee and return the generated ID."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO employees (first_name, last_name, department, phone_number, salary, hire_date) VALUES (?, ?, ?, ?, ?, ?)",
                (employee.first_name, employee.last_name, employee.department, employee.phone_number, employee.salary, employee.hire_date)
            )
            conn.commit()
            return cursor.lastrowid
    
    def update_employee(self, employee: Employee) -> bool:
        """Update an existing employee."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE employees SET first_name = ?, last_name = ?, department = ?, phone_number = ?, salary = ?, hire_date = ? WHERE id = ?",
                (employee.first_name, employee.last_name, employee.department, employee.phone_number, employee.salary, employee.hire_date, employee.id)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete an employee by ID."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_employees_by_department(self, department: str) -> List[Employee]:
        """Retrieve all employees in a specific department."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM employees WHERE department = ? ORDER BY last_name, first_name", (department,))
            rows = cursor.fetchall()
            return [Employee.from_dict(dict(row)) for row in rows]
    
    def search_employees_by_name(self, name_pattern: str) -> List[Employee]:
        """Search employees by name pattern."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM employees WHERE first_name LIKE ? OR last_name LIKE ? ORDER BY last_name, first_name", (f"%{name_pattern}%", f"%{name_pattern}%"))
            rows = cursor.fetchall()
            return [Employee.from_dict(dict(row)) for row in rows]
