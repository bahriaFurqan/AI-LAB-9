"""
View Package
MVC Architecture - View Layer

Handles all GUI components and user interface rendering
"""

from .ui_components import (
    NoticeWindow, StyledEntry, StyledLabel, FormFrame, ErrorLabel,
    EmployeeSearchFrame, EmployeeListFrame, EmployeeSelector, PendingSalaryFrame
)
from .main_window import IntegratedEmployeeSystem

__all__ = [
    'NoticeWindow', 'StyledEntry', 'StyledLabel', 'FormFrame', 'ErrorLabel',
    'EmployeeSearchFrame', 'EmployeeListFrame', 'EmployeeSelector', 'PendingSalaryFrame',
    'IntegratedEmployeeSystem'
]
