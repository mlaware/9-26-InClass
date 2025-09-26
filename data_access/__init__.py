"""
Data Access Layer package for the Employee Management System.
"""

from .database_connection import DatabaseConnection
from .employee_dao import EmployeeDAO
from .department_dao import DepartmentDAO

__all__ = ['DatabaseConnection', 'EmployeeDAO', 'DepartmentDAO']
