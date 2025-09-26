"""
Employee model class representing an employee entity.
"""

class Employee:
    def __init__(self, id=None, first_name=None, last_name=None, department=None, phone_number=None, salary=None, hire_date=None):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.department = department
        self.phone_number = phone_number
        self.salary = salary
        self.hire_date = hire_date
    
    @property
    def full_name(self):
        """Get the full name of the employee."""
        return f"{self.first_name} {self.last_name}" if self.first_name and self.last_name else ""
    
    def __str__(self):
        return f"ID: {self.id}, Name: {self.full_name}, Department: {self.department}, Phone: {self.phone_number}, Salary: ${self.salary:,.2f}, Hire Date: {self.hire_date}"
    
    def to_dict(self):
        """Convert employee to dictionary for database operations."""
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'department': self.department,
            'phone_number': self.phone_number,
            'salary': self.salary,
            'hire_date': self.hire_date
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create employee from dictionary (database row)."""
        return cls(
            id=data.get('id'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            department=data.get('department'),
            phone_number=data.get('phone_number'),
            salary=data.get('salary'),
            hire_date=data.get('hire_date')
        )
