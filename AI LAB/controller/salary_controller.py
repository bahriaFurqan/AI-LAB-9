"""
Salary Controller
Handles salary-related business logic
"""

from model import DatabaseManager, SalaryRecord
from utils import InputValidator, SalaryCalculator


class SalaryController:
    """Controller for Salary operations."""
    
    def __init__(self, model: DatabaseManager):
        """
        Initialize salary controller.
        
        Args:
            model: DatabaseManager instance
        """
        self.model = model
        self.validator = InputValidator()
        self.calculator = SalaryCalculator()
    
    def calculate_salary(self, wage: str, days: str) -> tuple:
        """
        Calculate salary.
        
        Args:
            wage: Daily wage as string
            days: Working days as string
            
        Returns:
            tuple: (success, message_or_wage, message_or_days, total_salary)
        """
        # Validate wage
        is_valid, result = self.validator.validate_wage(wage)
        if not is_valid:
            return False, result, None, None
        wage_val = result
        
        # Validate days
        is_valid, result = self.validator.validate_working_days(days)
        if not is_valid:
            return False, None, result, None
        days_val = result
        
        # Calculate
        total = self.calculator.calculate_total_salary(wage_val, days_val)
        return True, wage_val, days_val, total
    
    def create_salary_record(self, emp_id: str, wage: float, days: int) -> tuple:
        """Create salary record."""
        return self.model.salaries.add_salary_record(emp_id, wage, days)
    
    def get_salary_for_employee(self, emp_id: str) -> list:
        """Get all salary records for employee."""
        return self.model.salaries.get_salary_by_employee(emp_id)
    
    def get_latest_salary(self, emp_id: str) -> SalaryRecord:
        """Get latest salary record for employee."""
        return self.model.salaries.get_latest_salary(emp_id)
    
    def get_all_salaries(self) -> list:
        """Get all salary records."""
        return self.model.salaries.get_all_salaries()
    
    def delete_salary(self, salary_id: str) -> tuple:
        """Delete salary record."""
        return self.model.salaries.delete_salary_record(salary_id)
    
    def get_pending_salary_employees(self) -> list:
        """Get employees without salary records."""
        return self.model.get_employees_with_pending_salary()
    
    def get_salary_summary(self, emp_id: str) -> dict:
        """Get salary summary for employee."""
        return self.model.get_employee_salary_summary(emp_id)
    
    def get_breakdown(self, wage: float, days: int) -> str:
        """Get salary calculation breakdown."""
        return self.calculator.create_breakdown(wage, days, self.calculator.calculate_total_salary(wage, days))
