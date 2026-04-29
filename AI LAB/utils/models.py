"""
Models and Constants
Employee Registration and Salary Utility System

This module defines data models and application constants.
"""

from dataclasses import dataclass
from typing import Optional


# ============================================================================
# CONSTANTS
# ============================================================================

DEPARTMENTS = ["Select Department", "HR", "Finance", "IT", "Operations", "Marketing", "Sales"]

# UI Color Scheme
COLORS = {
    "primary_heading": "#2c3e50",      # Dark blue-gray
    "success": "#27ae60",               # Green
    "error": "#c0392b",                 # Red
    "background": "#f0f0f0",            # Light gray
    "info": "#2980b9",                  # Blue
    "label_bg_north": "#e8f4f8",        # Light blue
    "label_bg_east": "#e8f4e8",         # Light green
    "label_bg_south": "#f8f4e8",        # Light yellow
    "label_bg_west": "#f4e8e8",         # Light pink
}

# UI Fonts
FONTS = {
    "title": ("Arial", 14, "bold"),
    "label": ("Arial", 10),
    "heading": ("Arial", 11, "bold"),
    "large_result": ("Arial", 24, "bold"),
    "monospace": ("Courier", 10),
}

# Validation Patterns
VALIDATION_PATTERNS = {
    "name": r"^[a-zA-Z\s]+$",
    "email": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
}

# Wage and Day Limits
WAGE_LIMITS = {
    "min": 0,
    "description": "Daily wage must be greater than 0",
}

DAYS_LIMITS = {
    "min": 0,
    "max": 365,
    "description_min": "Number of working days must be greater than 0",
    "description_max": "Number of working days cannot exceed 365",
}

# ============================================================================
# DATA MODELS
# ============================================================================

@dataclass
class Employee:
    """Employee data model (legacy - use EmployeeRecord from backend_manager)."""
    first_name: str
    last_name: str
    email: str
    department: str
    
    def full_name(self) -> str:
        """Return full name."""
        return f"{self.first_name} {self.last_name}"


@dataclass
class SalaryData:
    """Salary calculation data model."""
    daily_wage: float
    working_days: int
    
    def total_salary(self) -> float:
        """Calculate total salary."""
        return self.daily_wage * self.working_days


@dataclass
class ValidationResult:
    """Result of validation operation."""
    is_valid: bool
    message: str
    value: Optional[float] = None


# Employee Status Constants
EMPLOYEE_STATUS = {
    "ALL": "All Employees",
    "PENDING_SALARY": "Pending Salary",
    "WITH_SALARY": "With Salary Records"
}
