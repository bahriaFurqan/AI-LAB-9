"""
Backend Manager Module
Employee and Salary Data Management

Handles:
- Employee database (create, read, update, delete)
- Employee ID generation
- Salary record management
- Employee search functionality
- Data persistence (JSON)
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict


@dataclass
class EmployeeRecord:
    """Employee record with ID and registration date."""
    emp_id: str
    first_name: str
    last_name: str
    email: str
    department: str
    registration_date: str
    
    def full_name(self) -> str:
        """Return full name."""
        return f"{self.first_name} {self.last_name}"
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return asdict(self)
    
    @staticmethod
    def from_dict(data: Dict) -> 'EmployeeRecord':
        """Create from dictionary."""
        return EmployeeRecord(**data)


@dataclass
class SalaryRecord:
    """Salary calculation record."""
    salary_id: str
    emp_id: str
    daily_wage: float
    working_days: int
    total_salary: float
    calculation_date: str
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return asdict(self)
    
    @staticmethod
    def from_dict(data: Dict) -> 'SalaryRecord':
        """Create from dictionary."""
        return SalaryRecord(**data)


class EmployeeManager:
    """Manages employee database operations."""
    
    def __init__(self, data_file: str = "employees.json"):
        """
        Initialize employee manager.
        
        Args:
            data_file: Path to JSON file for employee storage
        """
        self.data_file = data_file
        self.employees: List[EmployeeRecord] = []
        self.load_employees()
    
    def load_employees(self) -> None:
        """Load employees from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.employees = [EmployeeRecord.from_dict(emp) for emp in data]
            except (json.JSONDecodeError, KeyError):
                self.employees = []
        else:
            self.employees = []
    
    def save_employees(self) -> None:
        """Save employees to JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump([emp.to_dict() for emp in self.employees], f, indent=2)
    
    def generate_emp_id(self) -> str:
        """Generate unique employee ID."""
        if not self.employees:
            return "EMP001"
        
        # Extract numeric part from last employee ID
        last_id = self.employees[-1].emp_id
        numeric_part = int(last_id.replace("EMP", ""))
        new_id = f"EMP{str(numeric_part + 1).zfill(3)}"
        return new_id
    
    def add_employee(self, first_name: str, last_name: str, email: str, 
                     department: str) -> Tuple[bool, str, str]:
        """
        Add new employee.
        
        Args:
            first_name: Employee's first name
            last_name: Employee's last name
            email: Employee's email
            department: Employee's department
        
        Returns:
            Tuple of (success, message, emp_id)
        """
        # Check if email already exists
        if self.email_exists(email):
            return False, "Email already registered", ""
        
        emp_id = self.generate_emp_id()
        registration_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        employee = EmployeeRecord(
            emp_id=emp_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            department=department,
            registration_date=registration_date
        )
        
        self.employees.append(employee)
        self.save_employees()
        
        return True, f"Employee registered successfully with ID: {emp_id}", emp_id
    
    def get_employee_by_id(self, emp_id: str) -> Optional[EmployeeRecord]:
        """
        Get employee by ID.
        
        Args:
            emp_id: Employee ID
        
        Returns:
            EmployeeRecord or None
        """
        for emp in self.employees:
            if emp.emp_id == emp_id:
                return emp
        return None
    
    def get_employee_by_email(self, email: str) -> Optional[EmployeeRecord]:
        """
        Get employee by email.
        
        Args:
            email: Employee email
        
        Returns:
            EmployeeRecord or None
        """
        for emp in self.employees:
            if emp.email.lower() == email.lower():
                return emp
        return None
    
    def email_exists(self, email: str) -> bool:
        """Check if email already exists."""
        return self.get_employee_by_email(email) is not None
    
    def search_employees(self, query: str) -> List[EmployeeRecord]:
        """
        Search employees by ID, name, or email.
        
        Args:
            query: Search query
        
        Returns:
            List of matching employees
        """
        query = query.lower()
        results = []
        
        for emp in self.employees:
            if (query in emp.emp_id.lower() or
                query in emp.first_name.lower() or
                query in emp.last_name.lower() or
                query in emp.email.lower()):
                results.append(emp)
        
        return results
    
    def get_all_employees(self) -> List[EmployeeRecord]:
        """Get all employees."""
        return self.employees
    
    def delete_employee(self, emp_id: str) -> Tuple[bool, str]:
        """
        Delete employee by ID.
        
        Args:
            emp_id: Employee ID
        
        Returns:
            Tuple of (success, message)
        """
        for i, emp in enumerate(self.employees):
            if emp.emp_id == emp_id:
                self.employees.pop(i)
                self.save_employees()
                return True, f"Employee {emp_id} deleted successfully"
        
        return False, "Employee not found"
    
    def update_employee(self, emp_id: str, first_name: str, last_name: str,
                       email: str, department: str) -> Tuple[bool, str]:
        """
        Update employee information.
        
        Args:
            emp_id: Employee ID
            first_name: New first name
            last_name: New last name
            email: New email
            department: New department
        
        Returns:
            Tuple of (success, message)
        """
        employee = self.get_employee_by_id(emp_id)
        
        if not employee:
            return False, "Employee not found"
        
        # Check if new email already exists (and is different)
        if email != employee.email and self.email_exists(email):
            return False, "Email already registered"
        
        employee.first_name = first_name
        employee.last_name = last_name
        employee.email = email
        employee.department = department
        
        self.save_employees()
        return True, "Employee updated successfully"


class SalaryManager:
    """Manages salary records."""
    
    def __init__(self, data_file: str = "salary_records.json"):
        """
        Initialize salary manager.
        
        Args:
            data_file: Path to JSON file for salary records
        """
        self.data_file = data_file
        self.salaries: List[SalaryRecord] = []
        self.load_salaries()
    
    def load_salaries(self) -> None:
        """Load salary records from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.salaries = [SalaryRecord.from_dict(sal) for sal in data]
            except (json.JSONDecodeError, KeyError):
                self.salaries = []
        else:
            self.salaries = []
    
    def save_salaries(self) -> None:
        """Save salary records to JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump([sal.to_dict() for sal in self.salaries], f, indent=2)
    
    def generate_salary_id(self) -> str:
        """Generate unique salary record ID."""
        if not self.salaries:
            return "SAL001"
        
        numeric_part = int(self.salaries[-1].salary_id.replace("SAL", ""))
        new_id = f"SAL{str(numeric_part + 1).zfill(3)}"
        return new_id
    
    def add_salary_record(self, emp_id: str, daily_wage: float, 
                         working_days: int) -> Tuple[bool, str, str]:
        """
        Add salary record for employee.
        
        Args:
            emp_id: Employee ID
            daily_wage: Daily wage
            working_days: Number of working days
        
        Returns:
            Tuple of (success, message, salary_id)
        """
        salary_id = self.generate_salary_id()
        total_salary = daily_wage * working_days
        calculation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        salary = SalaryRecord(
            salary_id=salary_id,
            emp_id=emp_id,
            daily_wage=daily_wage,
            working_days=working_days,
            total_salary=total_salary,
            calculation_date=calculation_date
        )
        
        self.salaries.append(salary)
        self.save_salaries()
        
        return True, f"Salary record created successfully", salary_id
    
    def get_salary_by_employee(self, emp_id: str) -> List[SalaryRecord]:
        """
        Get all salary records for an employee.
        
        Args:
            emp_id: Employee ID
        
        Returns:
            List of salary records
        """
        return [sal for sal in self.salaries if sal.emp_id == emp_id]
    
    def get_latest_salary(self, emp_id: str) -> Optional[SalaryRecord]:
        """
        Get latest salary record for employee.
        
        Args:
            emp_id: Employee ID
        
        Returns:
            Latest SalaryRecord or None
        """
        records = self.get_salary_by_employee(emp_id)
        return records[-1] if records else None
    
    def has_salary_record(self, emp_id: str) -> bool:
        """Check if employee has any salary record."""
        return len(self.get_salary_by_employee(emp_id)) > 0
    
    def get_all_salaries(self) -> List[SalaryRecord]:
        """Get all salary records."""
        return self.salaries
    
    def delete_salary_record(self, salary_id: str) -> Tuple[bool, str]:
        """
        Delete salary record.
        
        Args:
            salary_id: Salary record ID
        
        Returns:
            Tuple of (success, message)
        """
        for i, sal in enumerate(self.salaries):
            if sal.salary_id == salary_id:
                self.salaries.pop(i)
                self.save_salaries()
                return True, "Salary record deleted"
        
        return False, "Salary record not found"


class DatabaseManager:
    """Main database manager coordinating employees and salaries."""
    
    def __init__(self):
        """Initialize database manager."""
        self.employees = EmployeeManager()
        self.salaries = SalaryManager()
    
    def get_employees_with_pending_salary(self) -> List[EmployeeRecord]:
        """Get employees who don't have salary records."""
        all_employees = self.employees.get_all_employees()
        pending = [emp for emp in all_employees 
                  if not self.salaries.has_salary_record(emp.emp_id)]
        return pending
    
    def get_employees_with_salary(self) -> List[EmployeeRecord]:
        """Get employees who have salary records."""
        all_employees = self.employees.get_all_employees()
        with_salary = [emp for emp in all_employees 
                      if self.salaries.has_salary_record(emp.emp_id)]
        return with_salary
    
    def get_employee_salary_summary(self, emp_id: str) -> Dict:
        """
        Get complete summary of employee and salary.
        
        Args:
            emp_id: Employee ID
        
        Returns:
            Dictionary with employee and salary info
        """
        employee = self.employees.get_employee_by_id(emp_id)
        if not employee:
            return {}
        
        salary_records = self.salaries.get_salary_by_employee(emp_id)
        latest_salary = self.salaries.get_latest_salary(emp_id)
        
        return {
            "employee": employee,
            "has_salary": len(salary_records) > 0,
            "salary_count": len(salary_records),
            "latest_salary": latest_salary,
            "all_salaries": salary_records
        }
