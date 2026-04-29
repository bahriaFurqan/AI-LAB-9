"""
Application Controller
Main controller coordinating all MVC operations
"""

from model import DatabaseManager
from .employee_controller import EmployeeController
from .salary_controller import SalaryController


class ApplicationController:
    """Main application controller coordinating all operations."""
    
    def __init__(self):
        """Initialize application controller."""
        self.model = DatabaseManager()
        self.employee_controller = EmployeeController(self.model)
        self.salary_controller = SalaryController(self.model)
    
    def get_model(self) -> DatabaseManager:
        """Get database model."""
        return self.model
    
    def get_employee_controller(self) -> EmployeeController:
        """Get employee controller."""
        return self.employee_controller
    
    def get_salary_controller(self) -> SalaryController:
        """Get salary controller."""
        return self.salary_controller

        return self.salary_controller
