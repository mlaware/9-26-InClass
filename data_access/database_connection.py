"""
Database connection management for the Employee Management System.
"""

import sqlite3
import os
from typing import Optional

class DatabaseConnection:
    """Manages database connections and provides connection context."""
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
        self._connection: Optional[sqlite3.Connection] = None
    
    def get_connection(self) -> sqlite3.Connection:
        """Get a database connection."""
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"Database file '{self.db_path}' not found")
        
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row  # Enable column access by name
        return connection
    
    def __enter__(self):
        """Context manager entry."""
        self._connection = self.get_connection()
        return self._connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        if self._connection:
            self._connection.close()
            self._connection = None
