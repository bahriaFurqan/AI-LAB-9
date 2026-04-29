"""
Model Package
MVC Architecture - Model Layer

Handles all data management and database operations
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from .database_manager import DatabaseManager, EmployeeRecord, SalaryRecord

__all__ = ['DatabaseManager', 'EmployeeRecord', 'SalaryRecord']
