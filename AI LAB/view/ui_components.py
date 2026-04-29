"""
UI Components Module
Frontend components for GUI

Provides reusable GUI components:
- NoticeWindow: Welcome screen with sticky position demonstrations
- Form fields and layouts
"""

import tkinter as tk
from tkinter import ttk
from utils import COLORS, FONTS


class NoticeWindow:
    """Display a welcome notice window demonstrating sticky positions."""
    
    def __init__(self, parent):
        """
        Initialize notice window.
        
        Args:
            parent: Parent window
        """
        self.parent = parent
        self.window = tk.Toplevel(parent)
        self.window.title("Welcome Notice")
        self.window.geometry("600x300")
        self.window.configure(bg=COLORS["background"])
        
        # Make it stay on top
        self.window.transient(parent)
        self.window.grab_set()
        
        # Create content
        self.create_notice_content()
    
    def create_notice_content(self):
        """Create notice content with welcome message."""
        
        # Main title
        main_label = ttk.Label(
            self.window,
            text="Welcome to Employee Registration and Salary Utility System",
            font=FONTS["title"],
            foreground=COLORS["primary_heading"]
        )
        main_label.pack(pady=30)
        
        # Description
        description = ttk.Label(
            self.window,
            text="This system provides efficient management of employee registration and salary calculations.\nValidation ensures data integrity and accuracy.",
            font=FONTS["label"],
            justify=tk.CENTER
        )
        description.pack(pady=20)
        
        # OK button
        ok_button = ttk.Button(
            self.window,
            text="OK",
            command=self.window.destroy,
            width=15
        )
        ok_button.pack(pady=20)


class StyledEntry(ttk.Entry):
    """A styled entry widget with consistent appearance."""
    
    def __init__(self, parent, **kwargs):
        """Initialize styled entry."""
        super().__init__(parent, width=30, font=FONTS["label"], **kwargs)


class StyledLabel(ttk.Label):
    """A styled label widget with consistent appearance."""
    
    def __init__(self, parent, text, **kwargs):
        """Initialize styled label."""
        super().__init__(parent, text=text, font=FONTS["label"], **kwargs)


class FormFrame(ttk.LabelFrame):
    """A styled form frame for organizing form fields."""
    
    def __init__(self, parent, text=None, **kwargs):
        """Initialize form frame."""
        super().__init__(parent, text=text, padding=15, **kwargs)


class ErrorLabel(ttk.Label):
    """A label for displaying error/success messages."""
    
    def __init__(self, parent, **kwargs):
        """Initialize error label."""
        super().__init__(
            parent,
            text="",
            foreground=COLORS["error"],
            font=FONTS["label"],
            **kwargs
        )
    
    def set_error(self, message: str):
        """Display error message."""
        self.config(text=f"✗ {message}", foreground=COLORS["error"])
    
    def set_success(self, message: str):
        """Display success message."""
        self.config(text=f"✓ {message}", foreground=COLORS["success"])
    
    def set_info(self, message: str):
        """Display info message."""
        self.config(text=f"✓ {message}", foreground=COLORS["info"])
    
    def clear(self):
        """Clear the message."""
        self.config(text="")


# ============================================================================
# ADVANCED UI COMPONENTS - EMPLOYEE MANAGEMENT
# ============================================================================

class EmployeeSearchFrame(ttk.Frame):
    """Frame for searching employees."""
    
    def __init__(self, parent, on_search_callback=None, **kwargs):
        """
        Initialize employee search frame.
        
        Args:
            parent: Parent widget
            on_search_callback: Callback function when search is performed
        """
        super().__init__(parent, **kwargs)
        self.on_search_callback = on_search_callback
        self.create_widgets()
    
    def create_widgets(self):
        """Create search widgets."""
        # Search label
        search_label = StyledLabel(self, "Search by ID, Name, or Email:")
        search_label.pack(anchor="w", pady=5)
        
        # Search entry frame
        search_entry_frame = ttk.Frame(self)
        search_entry_frame.pack(fill=tk.X, pady=5)
        
        # Search entry
        self.search_entry = StyledEntry(search_entry_frame)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.search_entry.bind("<KeyRelease>", self._on_search)
        
        # Clear button
        clear_btn = ttk.Button(
            search_entry_frame,
            text="Clear",
            command=self._clear_search
        )
        clear_btn.pack(side=tk.LEFT)
    
    def _on_search(self, event=None):
        """Handle search event."""
        query = self.search_entry.get()
        if self.on_search_callback:
            self.on_search_callback(query)
    
    def _clear_search(self):
        """Clear search."""
        self.search_entry.delete(0, tk.END)
        if self.on_search_callback:
            self.on_search_callback("")
    
    def get_search_query(self) -> str:
        """Get current search query."""
        return self.search_entry.get()


class EmployeeListFrame(ttk.Frame):
    """Frame for displaying employee list with treeview."""
    
    def __init__(self, parent, on_select_callback=None, **kwargs):
        """
        Initialize employee list frame.
        
        Args:
            parent: Parent widget
            on_select_callback: Callback when employee is selected
        """
        super().__init__(parent, **kwargs)
        self.on_select_callback = on_select_callback
        self.create_widgets()
    
    def create_widgets(self):
        """Create list widgets."""
        # Treeview frame
        tree_frame = ttk.Frame(self)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("emp_id", "name", "email", "department"),
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree.yview)
        
        # Define columns (heading removed from column method)
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("emp_id", anchor=tk.W, width=80)
        self.tree.column("name", anchor=tk.W, width=130)
        self.tree.column("email", anchor=tk.W, width=150)
        self.tree.column("department", anchor=tk.W, width=100)
        
        # Create headings
        self.tree.heading("#0", text="", anchor=tk.W)
        self.tree.heading("emp_id", text="Employee ID", anchor=tk.W)
        self.tree.heading("name", text="Name", anchor=tk.W)
        self.tree.heading("email", text="Email", anchor=tk.W)
        self.tree.heading("department", text="Department", anchor=tk.W)
        
        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
    
    def _on_select(self, event=None):
        """Handle employee selection."""
        selection = self.tree.selection()
        if selection and self.on_select_callback:
            item = selection[0]
            emp_data = self.tree.item(item)
            emp_id = emp_data['values'][0]
            self.on_select_callback(emp_id)
    
    def populate(self, employees):
        """
        Populate list with employees.
        
        Args:
            employees: List of EmployeeRecord objects
        """
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add employees
        for emp in employees:
            self.tree.insert("", "end", values=(
                emp.emp_id,
                emp.full_name(),
                emp.email,
                emp.department
            ))
    
    def clear(self):
        """Clear the list."""
        for item in self.tree.get_children():
            self.tree.delete(item)
    
    def get_selected_emp_id(self) -> str:
        """Get selected employee ID."""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            emp_data = self.tree.item(item)
            return emp_data['values'][0]
        return ""


class EmployeeSelector(ttk.Frame):
    """Frame for selecting an employee from dropdown/list."""
    
    def __init__(self, parent, employees_list=None, on_select_callback=None, **kwargs):
        """
        Initialize employee selector.
        
        Args:
            parent: Parent widget
            employees_list: List of EmployeeRecord objects
            on_select_callback: Callback when employee is selected
        """
        super().__init__(parent, **kwargs)
        self.employees = employees_list or []
        self.on_select_callback = on_select_callback
        self.create_widgets()
    
    def create_widgets(self):
        """Create selector widgets."""
        # Label
        label = StyledLabel(self, "Select Employee:")
        label.pack(anchor="w", pady=5)
        
        # Selector frame
        selector_frame = ttk.Frame(self)
        selector_frame.pack(fill=tk.X, pady=5)
        
        # Combobox for quick selection
        self.combo_values = [f"{emp.emp_id} - {emp.full_name()}" 
                            for emp in self.employees]
        
        self.selector = ttk.Combobox(
            selector_frame,
            values=self.combo_values,
            state="readonly",
            width=50
        )
        self.selector.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.selector.bind("<<ComboboxSelected>>", self._on_select)
        
        # Button to show list
        list_btn = ttk.Button(
            selector_frame,
            text="View List",
            command=self._show_list
        )
        list_btn.pack(side=tk.LEFT)
    
    def _on_select(self, event=None):
        """Handle selection from combo."""
        if self.on_select_callback:
            emp_id = self.get_selected_emp_id()
            if emp_id:
                self.on_select_callback(emp_id)
    
    def _show_list(self):
        """Show employee list in a new window (can be enhanced)."""
        pass
    
    def update_employees(self, employees_list):
        """
        Update employee list.
        
        Args:
            employees_list: List of EmployeeRecord objects
        """
        self.employees = employees_list
        self.combo_values = [f"{emp.emp_id} - {emp.full_name()}" 
                            for emp in self.employees]
        self.selector['values'] = self.combo_values
        self.selector.set("")
    
    def get_selected_emp_id(self) -> str:
        """Get selected employee ID."""
        selection = self.selector.get()
        if selection:
            # Extract emp_id from "EMP001 - Name"
            emp_id = selection.split(" - ")[0]
            return emp_id
        return ""
    
    def set_selected(self, emp_id: str):
        """Set selected employee by ID."""
        for i, combo_val in enumerate(self.combo_values):
            if combo_val.startswith(emp_id):
                self.selector.current(i)
                break


class PendingSalaryFrame(ttk.LabelFrame):
    """Frame displaying employees pending salary calculation."""
    
    def __init__(self, parent, **kwargs):
        """Initialize pending salary frame."""
        super().__init__(parent, text="Employees Pending Salary Calculation", padding=10, **kwargs)
        self.create_widgets()
    
    def create_widgets(self):
        """Create widgets."""
        # Info label
        self.info_label = StyledLabel(
            self,
            "No employees pending salary calculation"
        )
        self.info_label.pack(anchor="w", pady=5)
        
        # List frame with scrollbar
        list_frame = ttk.Frame(self)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(
            list_frame,
            columns=("emp_id", "name", "department"),
            height=6,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree.yview)
        
        # Define columns (heading removed from column method)
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("emp_id", anchor=tk.W, width=80)
        self.tree.column("name", anchor=tk.W, width=150)
        self.tree.column("department", anchor=tk.W, width=120)
        
        # Create headings
        self.tree.heading("#0", text="", anchor=tk.W)
        self.tree.heading("emp_id", text="ID", anchor=tk.W)
        self.tree.heading("name", text="Name", anchor=tk.W)
        self.tree.heading("department", text="Department", anchor=tk.W)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
    
    def populate(self, employees):
        """
        Populate with pending salary employees.
        
        Args:
            employees: List of EmployeeRecord objects
        """
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not employees:
            self.info_label.config(text="No employees pending salary calculation")
            return
        
        # Update info label
        self.info_label.config(
            text=f"Total: {len(employees)} employees pending salary calculation",
            foreground=COLORS["error"]
        )
        
        # Add employees
        for emp in employees:
            self.tree.insert("", "end", values=(
                emp.emp_id,
                emp.full_name(),
                emp.department
            ))
    
    def clear(self):
        """Clear the list."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.info_label.config(text="No employees pending salary calculation")
