"""
Employee Controller
Handles employee-related business logic
"""

from model import DatabaseManager, EmployeeRecord
from utils import InputValidator


class EmployeeController:
    """Controller for Employee operations."""
    
    def __init__(self, model: DatabaseManager):
        """
        Initialize employee controller.
        
        Args:
            model: DatabaseManager instance
        """
        self.model = model
        self.validator = InputValidator()
    
    def register_employee(self, first_name: str, last_name: str, 
                         email: str, department: str) -> tuple:
        """
        Register a new employee.
        
        Args:
            first_name: Employee's first name
            last_name: Employee's last name
            email: Employee's email address
            department: Employee's department
            
        Returns:
            tuple: (success, message, emp_id)
        """
        # Validate inputs
        is_valid, msg = self.validator.validate_name(first_name)
        if not is_valid:
            return False, msg, None
        
        is_valid, msg = self.validator.validate_name(last_name)
        if not is_valid:
            return False, msg, None
        
        is_valid, msg = self.validator.validate_email(email)
        if not is_valid:
            return False, msg, None
        
        is_valid, msg = self.validator.validate_department(department)
        if not is_valid:
            return False, msg, None
        
        # Add to model
        return self.model.employees.add_employee(first_name, last_name, email, department)
    
    def get_all_employees(self) -> list:
        """Get all employees."""
        return self.model.employees.get_all_employees()
    
    def search_employees(self, query: str) -> list:
        """Search employees by query."""
        if not query:
            return self.get_all_employees()
        return self.model.employees.search_employees(query)
    
    def get_employee_by_id(self, emp_id: str) -> EmployeeRecord:
        """Get employee by ID."""
        return self.model.employees.get_employee_by_id(emp_id)
    
    def get_employee_details(self, emp_id: str) -> dict:
        """Get complete employee details with salary info."""
        return self.model.get_employee_salary_summary(emp_id)
    
    def delete_employee(self, emp_id: str) -> tuple:
        """Delete employee."""
        return self.model.employees.delete_employee(emp_id)
    
    def update_employee(self, emp_id: str, **kwargs) -> tuple:
        """Update employee information."""
        return self.model.employees.update_employee(emp_id, **kwargs)
