"""
Main Entry Point
Employee Registration and Salary Utility System

MVC Architecture with Modular Structure:
- model/: Database and data management (EmployeeManager, SalaryManager)
- view/: GUI components (IntegratedEmployeeSystem, UI components)
- controller/: Business logic (EmployeeController, SalaryController, ApplicationController)
- utils/: Utilities (Validators, Calculator, Constants/Models)

Execute this file to run the application:
    python main.py
"""

import tkinter as tk
from view import IntegratedEmployeeSystem


def main():
    """Main entry point of the application."""
    root = tk.Tk()
    app = IntegratedEmployeeSystem(root)
    root.mainloop()


if __name__ == "__main__":
    main()
