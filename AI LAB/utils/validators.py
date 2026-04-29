"""
Validators Module
Input validation for Employee Registration and Salary System

Provides validation for:
- Employee names (letters and spaces only, no numbers)
- Email addresses (RFC standard email format)
- Department selections
- Daily wages (positive numbers)
- Working days (positive integers, max 365)
"""

import re
from .models import ValidationResult, VALIDATION_PATTERNS, WAGE_LIMITS, DAYS_LIMITS


class InputValidator:
    """Validates user inputs for the registration form and salary calculator."""
    
    @staticmethod
    def validate_name(name: str) -> tuple:
        """
        Validate name field.
        
        Returns:
            tuple: (is_valid, message)
        """
        if not name:
            return False, "Name cannot be empty."
        
        if any(char.isdigit() for char in name):
            return False, "Name cannot contain numeric values."
        
        if not re.match(VALIDATION_PATTERNS["name"], name):
            return False, "Name can only contain letters and spaces."
        
        return True, "Valid"
    
    @staticmethod
    def validate_email(email: str) -> tuple:
        """
        Validate email address.
        
        Returns:
            tuple: (is_valid, message)
        """
        if not email:
            return False, "Email cannot be empty."
        
        if not re.match(VALIDATION_PATTERNS["email"], email):
            return False, "Please enter a valid email address (e.g., user@example.com)."
        
        return True, "Valid"
    
    @staticmethod
    def validate_department(department: str) -> tuple:
        """
        Validate department selection.
        
        Returns:
            tuple: (is_valid, message)
        """
        if not department or department == "Select Department":
            return False, "Please select a valid department."
        
        return True, "Valid"
    
    @staticmethod
    def validate_wage(wage_str: str) -> tuple:
        """
        Validate daily wage input.
        
        Returns:
            tuple: (is_valid, message_or_value)
        """
        try:
            wage = float(wage_str)
            if wage <= WAGE_LIMITS["min"]:
                return False, WAGE_LIMITS["description"]
            return True, wage
        except ValueError:
            return False, "Daily wage must be a valid number."
    
    @staticmethod
    def validate_working_days(days_str: str) -> tuple:
        """
        Validate working days input.
        
        Returns:
            tuple: (is_valid, message_or_value)
        """
        try:
            days = int(days_str)
            if days <= DAYS_LIMITS["min"]:
                return False, DAYS_LIMITS["description_min"]
            if days > DAYS_LIMITS["max"]:
                return False, DAYS_LIMITS["description_max"]
            return True, days
        except ValueError:
            return False, "Number of working days must be a valid integer."


# ============================================================================
# VALIDATION EXAMPLES
# ============================================================================
"""
Valid Names: John, Mary Jane, Mohammad
Invalid Names: John123, D@e, 123John

Valid Emails: user@example.com, john.doe@company.co.in
Invalid Emails: user@domain, @domain.com, john@.com

Valid Wages: 1000, 500.50, 10000.25
Invalid Wages: abc, -100, 0

Valid Days: 25, 30, 250, 365
Invalid Days: 0, -10, 500, 25.5
"""
