"""
Main Window Module
Employee Registration and Salary Utility System with MVC Architecture

View Layer: Manages all GUI components and user interface
Uses Controller layer for business logic
"""

import tkinter as tk
from tkinter import ttk, messagebox

from utils import DEPARTMENTS, COLORS, FONTS
from controller import ApplicationController
from .ui_components import (
    NoticeWindow, StyledEntry, StyledLabel, FormFrame, ErrorLabel,
    EmployeeSearchFrame, EmployeeListFrame, EmployeeSelector, PendingSalaryFrame
)


class IntegratedEmployeeSystem:
    """
    Integrated Employee Registration and Salary Management System.
    
    VIEW LAYER: Responsible for all GUI rendering and user interaction
    Delegates business logic to controllers
    """
    
    def __init__(self, root):
        """
        Initialize the integrated application.
        
        Args:
            root: The root Tkinter window
        """
        self.root = root
        self.root.title("Employee Registration and Salary Utility System")
        self.root.geometry("950x750")
        self.root.configure(bg=COLORS["background"])
        
        # Initialize MVC Controller
        self.app_controller = ApplicationController()
        
        # Configure styles
        self.configure_styles()
        
        # Show welcome notice
        self.show_welcome_notice()
        
        # Create main content
        self.create_main_frame()
    
    def configure_styles(self):
        """Configure application styles."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors and fonts
        style.configure('TFrame', background=COLORS["background"])
        style.configure('TLabel', background=COLORS["background"], font=FONTS["label"])
        style.configure('Title.TLabel', font=FONTS["title"], foreground=COLORS["primary_heading"])
        style.configure('TButton', font=FONTS["label"])
        style.map('TButton', relief=[('pressed', tk.SUNKEN), ('!pressed', tk.RAISED)])
    
    def show_welcome_notice(self):
        """Display the welcome notice window."""
        NoticeWindow(self.root)
    
    def create_main_frame(self):
        """Create the main application frame with tabs."""
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_registration_tab()
        self.create_search_tab()
        self.create_salary_tab()
        self.create_history_tab()
    
    # =========================================================================
    # TAB 1: EMPLOYEE REGISTRATION
    # =========================================================================
    
    def create_registration_tab(self):
        """Create employee registration tab."""
        reg_tab = ttk.Frame(self.notebook)
        self.notebook.add(reg_tab, text="Employee Registration")
        
        # Title
        title = ttk.Label(
            reg_tab,
            text="Employee Registration Form",
            style="Title.TLabel"
        )
        title.pack(pady=15)
        
        # Form frame
        form_frame = FormFrame(reg_tab, text="Personal Information")
        form_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Employee ID display (auto-generated)
        StyledLabel(form_frame, text="Employee ID:").grid(row=0, column=0, sticky="w", pady=8)
        self.emp_id_display = StyledLabel(form_frame, text="Auto-generated on submission")
        self.emp_id_display.config(foreground=COLORS["info"])
        self.emp_id_display.grid(row=0, column=1, pady=8, padx=10, sticky="w")
        
        # First Name
        StyledLabel(form_frame, text="First Name:").grid(row=1, column=0, sticky="w", pady=8)
        self.first_name_entry = StyledEntry(form_frame)
        self.first_name_entry.grid(row=1, column=1, pady=8, padx=10, sticky="ew")
        
        # Last Name
        StyledLabel(form_frame, text="Last Name:").grid(row=2, column=0, sticky="w", pady=8)
        self.last_name_entry = StyledEntry(form_frame)
        self.last_name_entry.grid(row=2, column=1, pady=8, padx=10, sticky="ew")
        
        # Email Address
        StyledLabel(form_frame, text="Email Address:").grid(row=3, column=0, sticky="w", pady=8)
        self.email_entry = StyledEntry(form_frame)
        self.email_entry.grid(row=3, column=1, pady=8, padx=10, sticky="ew")
        
        # Department
        StyledLabel(form_frame, text="Department:").grid(row=4, column=0, sticky="w", pady=8)
        self.department_combo = ttk.Combobox(
            form_frame,
            values=DEPARTMENTS,
            state="readonly",
            width=28,
            font=FONTS["label"]
        )
        self.department_combo.set("Select Department")
        self.department_combo.grid(row=4, column=1, pady=8, padx=10, sticky="ew")
        
        # Message label
        self.registration_message = ErrorLabel(form_frame)
        self.registration_message.grid(row=5, column=0, columnspan=2, pady=10, sticky="w")
        
        form_frame.columnconfigure(1, weight=1)
        
        # Buttons
        button_frame = ttk.Frame(reg_tab)
        button_frame.pack(fill=tk.X, padx=15, pady=15)
        
        ttk.Button(button_frame, text="Submit", 
                  command=self.submit_registration).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_registration).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Reset", 
                  command=self.reset_registration).pack(side=tk.LEFT, padx=5)
    
    # =========================================================================
    # TAB 2: EMPLOYEE SEARCH
    # =========================================================================
    
    def create_search_tab(self):
        """Create employee search and view tab."""
        search_tab = ttk.Frame(self.notebook)
        self.notebook.add(search_tab, text="Employee Search")
        
        # Title
        title = ttk.Label(
            search_tab,
            text="Search and View Employees",
            style="Title.TLabel"
        )
        title.pack(pady=15)
        
        # Search frame
        search_container = FormFrame(search_tab, text="Search Options")
        search_container.pack(fill=tk.X, padx=15, pady=10)
        
        self.employee_search = EmployeeSearchFrame(
            search_container,
            on_search_callback=self.perform_employee_search
        )
        self.employee_search.pack(fill=tk.X)
        
        # Employee list frame
        list_container = FormFrame(search_tab, text="Employee List")
        list_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        self.employee_list = EmployeeListFrame(list_container)
        self.employee_list.pack(fill=tk.BOTH, expand=True)
        
        # Populate with all employees
        self.refresh_employee_list()
        
        # Button frame
        button_frame = ttk.Frame(search_tab)
        button_frame.pack(fill=tk.X, padx=15, pady=10)
        
        ttk.Button(button_frame, text="Refresh List", 
                  command=self.refresh_employee_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="View Details", 
                  command=self.view_employee_details).pack(side=tk.LEFT, padx=5)
    
    # =========================================================================
    # TAB 3: SALARY CALCULATOR
    # =========================================================================
    
    def create_salary_tab(self):
        """Create salary calculation tab."""
        salary_tab = ttk.Frame(self.notebook)
        self.notebook.add(salary_tab, text="Salary Calculator")
        
        # Title
        title = ttk.Label(
            salary_tab,
            text="Calculate Employee Salary",
            style="Title.TLabel"
        )
        title.pack(pady=15)
        
        # Main container with two sections
        container = ttk.PanedWindow(salary_tab, orient=tk.HORIZONTAL)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left side - Calculation
        left_frame = ttk.Frame(container)
        container.add(left_frame, weight=1)
        
        # Employee selection
        emp_select_frame = FormFrame(left_frame, text="Select Employee")
        emp_select_frame.pack(fill=tk.X, padx=5, pady=5)
        
        emp_controller = self.app_controller.get_employee_controller()
        employees = emp_controller.get_all_employees()
        self.salary_employee_selector = EmployeeSelector(
            emp_select_frame,
            employees_list=employees,
            on_select_callback=self.on_employee_selected_for_salary
        )
        self.salary_employee_selector.pack(fill=tk.X)
        
        # Salary input
        salary_input_frame = FormFrame(left_frame, text="Salary Details")
        salary_input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        StyledLabel(salary_input_frame, text="Daily Wage (₹):").grid(
            row=0, column=0, sticky="w", pady=8)
        self.wage_entry = StyledEntry(salary_input_frame)
        self.wage_entry.grid(row=0, column=1, pady=8, padx=10, sticky="ew")
        
        StyledLabel(salary_input_frame, text="Working Days:").grid(
            row=1, column=0, sticky="w", pady=8)
        self.days_entry = StyledEntry(salary_input_frame)
        self.days_entry.grid(row=1, column=1, pady=8, padx=10, sticky="ew")
        
        self.salary_message = ErrorLabel(salary_input_frame)
        self.salary_message.grid(row=2, column=0, columnspan=2, pady=10, sticky="w")
        
        salary_input_frame.columnconfigure(1, weight=1)
        
        # Buttons (Row 1)
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(button_frame, text="Calculate", 
                  command=self.calculate_salary).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_salary).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame, text="Create", 
                  command=self.save_salary_record).pack(side=tk.LEFT, padx=3)
        
        # Buttons (Row 2)
        button_frame2 = ttk.Frame(left_frame)
        button_frame2.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(button_frame2, text="Edit", 
                  command=self.load_salary_record).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame2, text="Delete", 
                  command=self.delete_current_salary).pack(side=tk.LEFT, padx=3)
        
        # Results
        results_frame = FormFrame(left_frame, text="Results")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        StyledLabel(results_frame, text="Total Salary (₹):").pack(anchor="w", pady=5)
        self.salary_result = ttk.Label(
            results_frame,
            text="0.00",
            font=FONTS["large_result"],
            foreground=COLORS["success"]
        )
        self.salary_result.pack(anchor="w", padx=20, pady=5)
        
        StyledLabel(results_frame, text="Breakdown:").pack(anchor="w", pady=(10, 5))
        self.breakdown_text = tk.Text(
            results_frame,
            height=8,
            width=40,
            font=FONTS["monospace"],
            relief=tk.SUNKEN
        )
        self.breakdown_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.breakdown_text.config(state=tk.DISABLED)
        
        # Right side - Pending salaries
        right_frame = ttk.Frame(container)
        container.add(right_frame, weight=1)
        
        self.pending_salary_frame = PendingSalaryFrame(right_frame)
        self.pending_salary_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Refresh pending list
        self.refresh_pending_salaries()
    
    # =========================================================================
    # TAB 4: SALARY HISTORY
    # =========================================================================
    
    def create_history_tab(self):
        """Create salary history tab."""
        history_tab = ttk.Frame(self.notebook)
        self.notebook.add(history_tab, text="Salary History")
        
        title = ttk.Label(
            history_tab,
            text="Salary Calculation History",
            style="Title.TLabel"
        )
        title.pack(pady=15)
        
        # History treeview
        history_frame = FormFrame(history_tab, text="All Salary Records")
        history_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.history_tree = ttk.Treeview(
            history_frame,
            columns=("salary_id", "emp_id", "name", "wage", "days", "total", "date"),
            height=15,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.history_tree.yview)
        
        # Define columns (heading removed from column method)
        self.history_tree.column("#0", width=0, stretch=tk.NO)
        self.history_tree.column("salary_id", anchor=tk.W, width=70)
        self.history_tree.column("emp_id", anchor=tk.W, width=70)
        self.history_tree.column("name", anchor=tk.W, width=130)
        self.history_tree.column("wage", anchor=tk.E, width=80)
        self.history_tree.column("days", anchor=tk.E, width=80)
        self.history_tree.column("total", anchor=tk.E, width=100)
        self.history_tree.column("date", anchor=tk.W, width=150)
        
        # Create headings
        self.history_tree.heading("#0", text="", anchor=tk.W)
        self.history_tree.heading("salary_id", text="Salary ID", anchor=tk.W)
        self.history_tree.heading("emp_id", text="Emp ID", anchor=tk.W)
        self.history_tree.heading("name", text="Employee Name", anchor=tk.W)
        self.history_tree.heading("wage", text="Daily Wage (₹)", anchor=tk.E)
        self.history_tree.heading("days", text="Working Days", anchor=tk.E)
        self.history_tree.heading("total", text="Total Salary (₹)", anchor=tk.E)
        self.history_tree.heading("date", text="Date", anchor=tk.W)
        
        self.history_tree.pack(fill=tk.BOTH, expand=True)
        
        # Populate history
        self.refresh_salary_history()
        
        # Button frame
        button_frame = ttk.Frame(history_tab)
        button_frame.pack(fill=tk.X, padx=15, pady=10)
        
        ttk.Button(button_frame, text="Refresh", 
                  command=self.refresh_salary_history).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Selected", 
                  command=self.delete_salary_record).pack(side=tk.LEFT, padx=5)
    
    # =========================================================================
    # REGISTRATION METHODS
    # =========================================================================
    
    def submit_registration(self):
        """Submit employee registration."""
        first_name = self.first_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        email = self.email_entry.get().strip()
        department = self.department_combo.get()
        
        # Use controller to register employee (handles validation)
        emp_controller = self.app_controller.get_employee_controller()
        success, msg, emp_id = emp_controller.register_employee(
            first_name, last_name, email, department
        )
        
        if success:
            self.registration_message.set_success(f"Registered! ID: {emp_id}")
            messagebox.showinfo("Success", f"{first_name} {last_name}\nEmployee ID: {emp_id}\nEmail: {email}\nDepartment: {department}")
            self.clear_registration()
            
            # Refresh employee list and selector
            self.refresh_employee_list()
            self.update_salary_employee_selector()
            self.refresh_pending_salaries()
        else:
            self.registration_message.set_error(msg)
            messagebox.showerror("Error", msg)
    
    def clear_registration(self):
        """Clear registration form."""
        self.first_name_entry.delete(0, tk.END)
        self.last_name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.department_combo.set("Select Department")
        self.emp_id_display.config(text="Auto-generated on submission")
        self.registration_message.clear()
    
    def reset_registration(self):
        """Reset registration form."""
        self.clear_registration()
        self.registration_message.set_info("Form reset")
    
    # =========================================================================
    # SEARCH METHODS
    # =========================================================================
    
    def perform_employee_search(self, query: str):
        """Perform employee search."""
        emp_controller = self.app_controller.get_employee_controller()
        employees = emp_controller.search_employees(query)
        self.employee_list.populate(employees)
    
    def refresh_employee_list(self):
        """Refresh employee list."""
        emp_controller = self.app_controller.get_employee_controller()
        employees = emp_controller.get_all_employees()
        self.employee_list.populate(employees)
    
    def view_employee_details(self):
        """View selected employee details."""
        emp_id = self.employee_list.get_selected_emp_id()
        if not emp_id:
            messagebox.showwarning("Warning", "Please select an employee")
            return
        
        emp_controller = self.app_controller.get_employee_controller()
        employee = emp_controller.get_employee_by_id(emp_id)
        if not employee:
            messagebox.showerror("Error", "Employee not found")
            return
        
        summary = emp_controller.get_employee_details(emp_id)
        
        details = f"""
        Employee ID: {employee.emp_id}
        Name: {employee.full_name()}
        Email: {employee.email}
        Department: {employee.department}
        Registration Date: {employee.registration_date}
        
        Salary Records: {summary['salary_count']}
        Has Latest Salary: {'Yes' if summary['latest_salary'] else 'No'}
        """
        
        if summary['latest_salary']:
            latest = summary['latest_salary']
            details += f"\n\nLatest Salary:\nDaily Wage: ₹{latest.daily_wage:.2f}\nWorking Days: {latest.working_days}\nTotal: ₹{latest.total_salary:.2f}\nDate: {latest.calculation_date}"
        
        messagebox.showinfo("Employee Details", details)
    
    # =========================================================================
    # SALARY METHODS
    # =========================================================================
    
    def on_employee_selected_for_salary(self, emp_id: str):
        """Handle employee selection for salary."""
        # Can be extended to auto-fill previous data
        pass
    
    def update_salary_employee_selector(self):
        """Update employee list in selector."""
        emp_controller = self.app_controller.get_employee_controller()
        employees = emp_controller.get_all_employees()
        self.salary_employee_selector.update_employees(employees)
    
    def calculate_salary(self):
        """Calculate salary."""
        emp_id = self.salary_employee_selector.get_selected_emp_id()
        if not emp_id:
            self.salary_message.set_error("Please select an employee")
            return
        
        wage_str = self.wage_entry.get().strip()
        days_str = self.days_entry.get().strip()
        
        # Use controller to validate and calculate
        salary_controller = self.app_controller.get_salary_controller()
        success, wage, days, total = salary_controller.calculate_salary(wage_str, days_str)
        
        if not success:
            # wage contains error message
            self.salary_message.set_error(wage)
            return
        
        # Display result
        self.salary_result.config(text=f"{total:.2f}")
        
        # Get breakdown from controller
        breakdown = salary_controller.get_breakdown(wage, days)
        breakdown = f"""
Salary Calculation Details
{'='*40}
Employee ID: {emp_id}
Daily Wage (₹):        {wage:.2f}
Working Days:         {days}
{'='*40}
Calculation: {wage:.2f} × {days}
Total Salary: ₹{total:.2f}
{'='*40}
        """.strip()
        
        self.breakdown_text.config(state=tk.NORMAL)
        self.breakdown_text.delete(1.0, tk.END)
        self.breakdown_text.insert(1.0, breakdown)
        self.breakdown_text.config(state=tk.DISABLED)
        
        self.salary_message.set_success("Calculation completed")
        
        # Store for saving
        self.current_calculation = {
            'emp_id': emp_id,
            'wage': wage,
            'days': days,
            'total': total
        }
    
    def clear_salary(self):
        """Clear salary calculator."""
        self.wage_entry.delete(0, tk.END)
        self.days_entry.delete(0, tk.END)
        self.salary_result.config(text="0.00")
        self.breakdown_text.config(state=tk.NORMAL)
        self.breakdown_text.delete(1.0, tk.END)
        self.breakdown_text.config(state=tk.DISABLED)
        self.salary_message.clear()
        self.current_calculation = None
    
    def save_salary_record(self):
        """Save salary record to database."""
        if not hasattr(self, 'current_calculation') or not self.current_calculation:
            messagebox.showwarning("Warning", "Please calculate salary first")
            return
        
        calc = self.current_calculation
        salary_controller = self.app_controller.get_salary_controller()
        success, msg, salary_id = salary_controller.create_salary_record(
            calc['emp_id'],
            calc['wage'],
            calc['days']
        )
        
        if success:
            messagebox.showinfo("Success", f"Salary record saved\nSalary ID: {salary_id}")
            self.clear_salary()
            self.refresh_pending_salaries()
            self.refresh_salary_history()
        else:
            messagebox.showerror("Error", msg)
    
    def refresh_pending_salaries(self):
        """Refresh pending salary list."""
        salary_controller = self.app_controller.get_salary_controller()
        pending = salary_controller.get_pending_salary_employees()
        self.pending_salary_frame.populate(pending)
    
    def refresh_salary_history(self):
        """Refresh salary history."""
        # Clear existing
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Get all salaries
        salary_controller = self.app_controller.get_salary_controller()
        emp_controller = self.app_controller.get_employee_controller()
        all_salaries = salary_controller.get_all_salaries()
        
        # Populate
        for salary in all_salaries:
            employee = emp_controller.get_employee_by_id(salary.emp_id)
            if employee:
                self.history_tree.insert("", "end", values=(
                    salary.salary_id,
                    salary.emp_id,
                    employee.full_name(),
                    f"{salary.daily_wage:.2f}",
                    salary.working_days,
                    f"{salary.total_salary:.2f}",
                    salary.calculation_date
                ))
    
    def delete_salary_record(self):
        """Delete selected salary record."""
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a record to delete")
            return
        
        item = selection[0]
        salary_id = self.history_tree.item(item)['values'][0]
        
        if messagebox.askyesno("Confirm", "Delete this salary record?"):
            salary_controller = self.app_controller.get_salary_controller()
            success, msg = salary_controller.delete_salary(salary_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.refresh_salary_history()
                self.refresh_pending_salaries()
            else:
                messagebox.showerror("Error", msg)
    
    def load_salary_record(self):
        """Load latest salary record for selected employee."""
        emp_id = self.salary_employee_selector.get_selected_emp_id()
        if not emp_id:
            messagebox.showwarning("Warning", "Please select an employee")
            return
        
        # Get latest salary for this employee
        salary_controller = self.app_controller.get_salary_controller()
        latest_salary = salary_controller.get_latest_salary(emp_id)
        
        if not latest_salary:
            messagebox.showinfo("Info", "No salary records found for this employee")
            return
        
        # Load into form
        self.wage_entry.delete(0, tk.END)
        self.wage_entry.insert(0, str(latest_salary.daily_wage))
        
        self.days_entry.delete(0, tk.END)
        self.days_entry.insert(0, str(latest_salary.working_days))
        
        # Display result
        total = latest_salary.total_salary
        self.salary_result.config(text=f"{total:.2f}")
        
        breakdown = f"""
Loaded Salary Record
{'='*40}
Salary ID: {latest_salary.salary_id}
Employee ID: {emp_id}
Daily Wage (₹):        {latest_salary.daily_wage:.2f}
Working Days:         {latest_salary.working_days}
{'='*40}
Total Salary: ₹{total:.2f}
Calculated: {latest_salary.calculation_date}
{'='*40}
(Ready to edit or delete)
        """.strip()
        
        self.breakdown_text.config(state=tk.NORMAL)
        self.breakdown_text.delete(1.0, tk.END)
        self.breakdown_text.insert(1.0, breakdown)
        self.breakdown_text.config(state=tk.DISABLED)
        
        self.salary_message.set_info(f"Loaded latest salary for {emp_id} - Click Calculate to update")
        
        # Store current salary ID for potential update
        self.current_salary_id = latest_salary.salary_id
        self.current_calculation = {
            'emp_id': emp_id,
            'wage': latest_salary.daily_wage,
            'days': latest_salary.working_days,
            'total': total
        }
    
    def delete_current_salary(self):
        """Delete current salary record for selected employee."""
        if not hasattr(self, 'current_salary_id'):
            messagebox.showwarning("Warning", "Please load a salary record first using 'Edit'")
            return
        
        salary_id = self.current_salary_id
        emp_id = self.salary_employee_selector.get_selected_emp_id()
        
        if not emp_id:
            messagebox.showwarning("Warning", "Please select an employee")
            return
        
        if messagebox.askyesno("Confirm", f"Delete salary record {salary_id} for {emp_id}?"):
            salary_controller = self.app_controller.get_salary_controller()
            success, msg = salary_controller.delete_salary(salary_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.clear_salary()
                self.refresh_salary_history()
                self.refresh_pending_salaries()
                self.salary_message.set_success(f"Deleted {salary_id}")
            else:
                messagebox.showerror("Error", msg)

