# Employee Management System

A console-based Employee Management System built with MVC (Model-View-Controller) architecture in Python.

## Features

- **Create New Employee**: Add new employees to the database
- **Edit Existing Employee**: Update employee information
- **Delete Existing Employee**: Remove employees from the database
- **Display Employees**: View all employees with search functionality
- **Quit**: Exit the application

## Architecture

The application follows MVC architecture with the following components:

### Models (`models/`)
- `Employee`: Represents an employee entity
- `Department`: Represents a department entity

### Views (`views/`)
- `EmployeeView`: Handles user interface and display logic

### Controllers (`controllers/`)
- `EmployeeController`: Contains business logic and validation

### Data Access Layer (`data_access/`)
- `DatabaseConnection`: Manages database connections
- `EmployeeDAO`: Data Access Object for employee operations
- `DepartmentDAO`: Data Access Object for department operations

## Requirements

- Python 3.6+
- SQLite3 (included with Python)
- `employees.db` database file

## Database Schema

The application expects a SQLite database with the following tables:

### Departments Table
```sql
CREATE TABLE departments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);
```

### Employees Table
```sql
CREATE TABLE employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER,
    salary REAL,
    hire_date TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);
```

## Usage

1. **Run the application**:
   ```bash
   python main.py
   ```

2. **Follow the menu prompts**:
   - Choose option 1-5 from the main menu
   - Follow the prompts for each operation
   - Use Ctrl+C to exit at any time

## Menu Options

1. **Create New Employee**
   - Enter employee name, department ID, salary, and hire date
   - Validates all inputs before creating

2. **Edit Existing Employee**
   - Select employee by ID
   - Update any or all fields
   - Press Enter to keep current values

3. **Delete Existing Employee**
   - Select employee by ID
   - Confirm deletion before proceeding

4. **Display Employees**
   - Shows all employees in a formatted table
   - Option to search by name

5. **Quit**
   - Exits the application gracefully

## Error Handling

The application includes comprehensive error handling for:
- Invalid input validation
- Database connection issues
- Missing records
- Data type validation
- Business rule enforcement

## Example Usage

```
==================================================
    EMPLOYEE MANAGEMENT SYSTEM
==================================================
1. Create New Employee
2. Edit Existing Employee
3. Delete Existing Employee
4. Display Employees
5. Quit
==================================================

Enter your choice (1-5): 4

ID    Name                 Department      Salary       Hire Date   
----------------------------------------------------------------------
1     Alice Smith         HR              $60,000.00   2020-01-15  
2     Bob Johnson         Engineering     $80,000.00   2019-03-22  
3     Carol Lee           Engineering     $95,000.00   2018-07-10  
4     David Kim           Sales           $55,000.00   2021-11-01  
5     Eva Brown           HR              $62,000.00   2022-05-18  
6     John Smith          HR              $65,000.00   2024-01-15  
```

## File Structure

```
├── main.py                    # Main application entry point
├── models/                    # Model classes
│   ├── __init__.py
│   ├── employee.py
│   └── department.py
├── views/                     # View classes
│   ├── __init__.py
│   └── employee_view.py
├── controllers/               # Controller classes
│   ├── __init__.py
│   └── employee_controller.py
├── data_access/              # Data Access Layer
│   ├── __init__.py
│   ├── database_connection.py
│   ├── employee_dao.py
│   └── department_dao.py
├── employees.db              # SQLite database
└── README.md                 # This file
```