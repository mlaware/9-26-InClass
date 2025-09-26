"""
Department model class representing a department entity.
"""

class Department:
    def __init__(self, id=None, name=None):
        self.id = id
        self.name = name
    
    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}"
    
    def to_dict(self):
        """Convert department to dictionary for database operations."""
        return {
            'id': self.id,
            'name': self.name
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create department from dictionary (database row)."""
        return cls(
            id=data.get('id'),
            name=data.get('name')
        )
