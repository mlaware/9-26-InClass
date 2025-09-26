"""
Data Access Object for Department operations.
"""

from typing import List, Optional
from models.department import Department
from .database_connection import DatabaseConnection

class DepartmentDAO:
    """Data Access Object for Department database operations."""
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
    
    def get_all_departments(self) -> List[Department]:
        """Retrieve all departments from the database."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departments ORDER BY id")
            rows = cursor.fetchall()
            return [Department.from_dict(dict(row)) for row in rows]
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        """Retrieve a department by ID."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departments WHERE id = ?", (department_id,))
            row = cursor.fetchone()
            return Department.from_dict(dict(row)) if row else None
    
    def get_department_by_name(self, name: str) -> Optional[Department]:
        """Retrieve a department by name."""
        with DatabaseConnection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departments WHERE name = ?", (name,))
            row = cursor.fetchone()
            return Department.from_dict(dict(row)) if row else None
