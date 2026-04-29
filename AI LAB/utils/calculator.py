"""
Calculator Module
Salary calculation functionality

Handles all salary-related calculations and formatting.
"""

from .models import SalaryData


class SalaryCalculator:
    """Handles salary calculations and formatting."""
    
    @staticmethod
    def calculate_total_salary(daily_wage: float, working_days: int) -> float:
        """
        Calculate total salary.
        
        Formula: Total Salary = Daily Wage × Working Days
        
        Args:
            daily_wage (float): Daily wage amount
            working_days (int): Number of working days
            
        Returns:
            float: Total salary amount
        """
        return daily_wage * working_days
    
    @staticmethod
    def format_salary(salary: float, currency_symbol: str = "₹") -> str:
        """
        Format salary for display.
        
        Args:
            salary (float): Salary amount
            currency_symbol (str): Currency symbol (default: ₹)
            
        Returns:
            str: Formatted salary string
        """
        return f"{salary:,.2f}"
    
    @staticmethod
    def create_breakdown(daily_wage: float, working_days: int, total_salary: float) -> str:
        """
        Create detailed calculation breakdown.
        
        Shows:
        - Daily wage
        - Number of working days
        - Calculation formula
        - Total salary result
        
        Args:
            daily_wage (float): Daily wage amount
            working_days (int): Number of working days
            total_salary (float): Calculated total salary
            
        Returns:
            str: Formatted breakdown text
        """
        breakdown = f"""
Salary Calculation Details
{'='*40}
Daily Wage (₹):          {daily_wage:.2f}
Number of Working Days: {working_days}
{'='*40}
Calculation: {daily_wage:.2f} × {working_days} = {total_salary:.2f}
{'='*40}
TOTAL SALARY (₹):       {total_salary:.2f}
        """.strip()
        
        return breakdown
    
    @staticmethod
    def validate_and_calculate(daily_wage: float, working_days: int) -> tuple:
        """
        Validate input and calculate salary.
        
        Args:
            daily_wage (float): Daily wage amount
            working_days (int): Number of working days
            
        Returns:
            tuple: (total_salary, breakdown_text)
        """
        total_salary = SalaryCalculator.calculate_total_salary(daily_wage, working_days)
        breakdown = SalaryCalculator.create_breakdown(daily_wage, working_days, total_salary)
        
        return total_salary, breakdown


# ============================================================================
# CALCULATION EXAMPLES
# ============================================================================
"""
Example 1: Monthly Salary
Daily Wage: 1000
Working Days: 25
Total: 1000 × 25 = 25,000

Example 2: Quarterly Salary
Daily Wage: 500
Working Days: 70
Total: 500 × 70 = 35,000

Example 3: Annual Salary
Daily Wage: 750
Working Days: 250
Total: 750 × 250 = 187,500
"""
