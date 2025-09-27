import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import statistics
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

class SmartBudgetTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Smart Budget Tracker")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1a1a2e')
        
        # Data files
        self.expenses_file = "expenses.json"
        self.budget_file = "budget.json"
        self.expenses = self.load_expenses()
        self.budget = self.load_budget()
        
        # Configure styles
        self.setup_styles()
        
        # Create main notebook
        self.create_notebook()
        
        # Update display
        self.update_dashboard()
    
    def setup_styles(self):
        """Setup custom styles for the application"""
        style = ttk.Style()
        
        # Configure notebook style with new colors
        style.configure('TNotebook', background='#16213e', borderwidth=0)
        style.configure('TNotebook.Tab', background='#16213e', foreground='blue', 
                       padding=[20, 10], font=('Arial', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', '#FF4757'), ('active', '#FF6B9D')])
        
        # Configure frame styles with new colors
        style.configure('Title.TLabel', background='#1a1a2e', foreground='#FFFFFF', 
                       font=('Arial', 18, 'bold'))
        style.configure('Header.TLabel', background='#16213e', foreground='#FFFFFF', 
                       font=('Arial', 12, 'bold'))
        style.configure('Info.TLabel', background='#16213e', foreground='#FFFFFF', 
                       font=('Arial', 10))
        
        # Configure button styles with vibrant colors
        style.configure('Success.TButton', background='#2ED573', foreground='white',
                       font=('Arial', 10, 'bold'))
        style.configure('Warning.TButton', background='#FFA502', foreground='white',
                       font=('Arial', 10, 'bold'))
        style.configure('Danger.TButton', background='#FF4757', foreground='white',
                       font=('Arial', 10, 'bold'))
        style.configure('Info.TButton', background='#1E90FF', foreground='white',
                       font=('Arial', 10, 'bold'))
        
        # Configure entry styles with new colors
        style.configure('Custom.TEntry', fieldbackground='#E0E0E0', foreground='#1a1a2e',
                       font=('Arial', 10))
        
        # Configure combobox styles
        style.configure('Custom.TCombobox', fieldbackground='#E0E0E0', foreground='#1a1a2e',
                       font=('Arial', 10))
        
        # Configure LabelFrame styles
        style.configure('TLabelFrame', background='#16213e', foreground='#FFFFFF',
                       font=('Arial', 10, 'bold'))
        style.configure('TLabelFrame.Label', background='#16213e', foreground='#FFFFFF',
                       font=('Arial', 10, 'bold'))
    
    def load_expenses(self) -> List[Dict]:
        """Load expenses from JSON file"""
        if os.path.exists(self.expenses_file):
            try:
                with open(self.expenses_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_expenses(self):
        """Save expenses to JSON file"""
        with open(self.expenses_file, 'w') as f:
            json.dump(self.expenses, f, indent=2)
    
    def load_budget(self) -> Dict:
        """Load budget settings from JSON file"""
        if os.path.exists(self.budget_file):
            try:
                with open(self.budget_file, 'r') as f:
                    return json.load(f)
            except:
                return {"monthly_budget": 0, "categories": {}}
        return {"monthly_budget": 0, "categories": {}}
    
    def save_budget(self):
        """Save budget settings to JSON file"""
        with open(self.budget_file, 'w') as f:
            json.dump(self.budget, f, indent=2)
    
    def create_notebook(self):
        """Create the main notebook with tabs"""
        # Main notebook
        self.notebook = ttk.Notebook(self.root, style='TNotebook')
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_add_expense_tab()
        self.create_expenses_tab()
    
    def create_dashboard_tab(self):
        """Create the dashboard tab with summary and charts"""
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_frame, text="📊 Dashboard")
        self.dashboard_frame.configure(style='TFrame')
        
        # Configure grid
        self.dashboard_frame.columnconfigure(0, weight=1)
        self.dashboard_frame.columnconfigure(1, weight=1)
        self.dashboard_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(self.dashboard_frame, text="💰 Smart Budget Dashboard", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(10, 20), sticky=tk.W+tk.E)
        
        # Left panel - Summary and Progress
        left_panel = ttk.Frame(self.dashboard_frame)
        left_panel.grid(row=1, column=0, sticky=tk.N+tk.S+tk.E+tk.W, padx=(0, 10))
        left_panel.columnconfigure(0, weight=1)
        
        # Budget Summary Frame
        summary_frame = ttk.LabelFrame(left_panel, text="💰 Budget Summary", 
                                      padding=15)
        summary_frame.grid(row=0, column=0, sticky=tk.W+tk.E, pady=(0, 10))
        summary_frame.columnconfigure(0, weight=1)
        
        self.summary_text = tk.Text(summary_frame, height=12, width=40, 
                                   font=("Arial", 10), wrap=tk.WORD,
                                   bg='#E0E0E0', fg='#1a1a2e', relief='flat',
                                   borderwidth=0, padx=10, pady=10)
        self.summary_text.grid(row=0, column=0, sticky=tk.W+tk.E)
        
        # Progress Bar Frame
        progress_frame = ttk.LabelFrame(left_panel, text="📈 Budget Progress", 
                                       padding=15)
        progress_frame.grid(row=1, column=0, sticky=tk.W+tk.E, pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=300)
        self.progress_bar.grid(row=0, column=0, sticky=tk.W+tk.E, pady=(0, 10))
        
        self.progress_label = ttk.Label(progress_frame, text="", style='Header.TLabel')
        self.progress_label.grid(row=1, column=0)
        
        # Motivational Alert Frame
        self.alert_frame = ttk.LabelFrame(left_panel, text="💬 Status Alert", 
                                         padding=15)
        self.alert_frame.grid(row=2, column=0, sticky=tk.W+tk.E)
        self.alert_frame.columnconfigure(0, weight=1)
        
        self.alert_label = ttk.Label(self.alert_frame, text="", style='Info.TLabel',
                                    wraplength=300, justify=tk.CENTER)
        self.alert_label.grid(row=0, column=0)
        
        # Right panel - Charts
        right_panel = ttk.Frame(self.dashboard_frame)
        right_panel.grid(row=1, column=1, sticky=tk.N+tk.S+tk.E+tk.W)
        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(0, weight=1)
        right_panel.rowconfigure(1, weight=1)
        
        # Pie Chart Frame
        pie_frame = ttk.LabelFrame(right_panel, text="🥧 Category Breakdown", 
                                  padding=10)
        pie_frame.grid(row=0, column=0, sticky=tk.N+tk.S+tk.E+tk.W, pady=(0, 10))
        pie_frame.columnconfigure(0, weight=1)
        pie_frame.rowconfigure(0, weight=1)
        
        # Create pie chart
        self.create_pie_chart(pie_frame)
        
        # Bar Chart Frame
        bar_frame = ttk.LabelFrame(right_panel, text="📊 Weekly Spending Trend", 
                                  padding=10)
        bar_frame.grid(row=1, column=0, sticky=tk.N+tk.S+tk.E+tk.W)
        bar_frame.columnconfigure(0, weight=1)
        bar_frame.rowconfigure(0, weight=1)
        
        # Create bar chart
        self.create_bar_chart(bar_frame)
    
    def create_pie_chart(self, parent):
        """Create pie chart for category breakdown"""
        self.pie_fig = Figure(figsize=(6, 4), facecolor='#16213e')
        self.pie_ax = self.pie_fig.add_subplot(111)
        self.pie_ax.set_facecolor('#16213e')
        
        self.pie_canvas = FigureCanvasTkAgg(self.pie_fig, parent)
        self.pie_canvas.get_tk_widget().grid(row=0, column=0, sticky=tk.N+tk.S+tk.E+tk.W)
    
    def create_bar_chart(self, parent):
        """Create bar chart for spending trends"""
        self.bar_fig = Figure(figsize=(6, 4), facecolor='#16213e')
        self.bar_ax = self.bar_fig.add_subplot(111)
        self.bar_ax.set_facecolor('#16213e')
        
        self.bar_canvas = FigureCanvasTkAgg(self.bar_fig, parent)
        self.bar_canvas.get_tk_widget().grid(row=0, column=0, sticky=tk.N+tk.S+tk.E+tk.W)
    
    def create_add_expense_tab(self):
        """Create the add expense tab"""
        self.add_expense_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.add_expense_frame, text="🧾 Add Expense")
        
        # Configure grid
        self.add_expense_frame.columnconfigure(0, weight=1)
        self.add_expense_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(self.add_expense_frame, text="🧾 Add New Expense", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, pady=(20, 30), sticky=tk.W+tk.E)
        
        # Form frame
        form_frame = ttk.LabelFrame(self.add_expense_frame, text="📝 Expense Details", 
                                   padding=30)
        form_frame.grid(row=1, column=0, sticky=tk.N+tk.S+tk.E+tk.W, padx=50)
        form_frame.columnconfigure(1, weight=1)
        
        # Amount field
        ttk.Label(form_frame, text="💰 Amount ($):", style='Header.TLabel').grid(
            row=0, column=0, sticky=tk.W, pady=(0, 15), padx=(0, 20))
        self.amount_var = tk.StringVar()
        amount_entry = ttk.Entry(form_frame, textvariable=self.amount_var, 
                                style='Custom.TEntry', width=20)
        amount_entry.grid(row=0, column=1, sticky=tk.W, pady=(0, 15))
        amount_entry.configure(cursor="xterm")
        
        # Category field
        ttk.Label(form_frame, text="📂 Category:", style='Header.TLabel').grid(
            row=1, column=0, sticky=tk.W, pady=(0, 15), padx=(0, 20))
        self.category_var = tk.StringVar()
        category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, 
                                     style='Custom.TCombobox', width=18)
        category_combo['values'] = ("🍔 Food", "🚗 Transportation", "🎬 Entertainment", 
                                   "🛍️ Shopping", "💳 Bills", "🔧 Other")
        category_combo.grid(row=1, column=1, sticky=tk.W, pady=(0, 15))
        category_combo.configure(cursor="xterm")
        
        # Description field
        ttk.Label(form_frame, text="📝 Description:", style='Header.TLabel').grid(
            row=2, column=0, sticky=tk.W, pady=(0, 15), padx=(0, 20))
        self.description_var = tk.StringVar()
        desc_entry = ttk.Entry(form_frame, textvariable=self.description_var, 
                              style='Custom.TEntry', width=30)
        desc_entry.grid(row=2, column=1, sticky=tk.W, pady=(0, 15))
        desc_entry.configure(cursor="xterm")
        
        # Date field
        ttk.Label(form_frame, text="📅 Date:", style='Header.TLabel').grid(
            row=3, column=0, sticky=tk.W, pady=(0, 15), padx=(0, 20))
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        date_entry = ttk.Entry(form_frame, textvariable=self.date_var, 
                              style='Custom.TEntry', width=20)
        date_entry.grid(row=3, column=1, sticky=tk.W, pady=(0, 15))
        date_entry.configure(cursor="xterm")
        
        # Buttons frame
        buttons_frame = ttk.Frame(form_frame)
        buttons_frame.grid(row=4, column=0, columnspan=2, pady=(20, 0))
        
        # Add expense button
        add_btn = ttk.Button(buttons_frame, text="✅ Add Expense", 
                            command=self.add_expense, style='Success.TButton',
                            width=15)
        add_btn.grid(row=0, column=0, padx=(0, 10))
        add_btn.configure(cursor="hand2")
        
        # Clear button
        clear_btn = ttk.Button(buttons_frame, text="🗑️ Clear Form", 
                              command=self.clear_form, style='Warning.TButton',
                              width=15)
        clear_btn.grid(row=0, column=1)
        clear_btn.configure(cursor="hand2")
    
    def create_expenses_tab(self):
        """Create the expenses list tab"""
        self.expenses_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.expenses_frame, text="📋 Expenses")
        
        # Configure grid
        self.expenses_frame.columnconfigure(0, weight=1)
        self.expenses_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(self.expenses_frame, text="📋 Recent Expenses", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, pady=(20, 20), sticky=tk.W+tk.E)
        
        # Expenses table frame
        table_frame = ttk.LabelFrame(self.expenses_frame, text="📊 Expense History", 
                                    padding=15)
        table_frame.grid(row=1, column=0, sticky=tk.N+tk.S+tk.E+tk.W, padx=20)
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Treeview for expenses
        columns = ("Date", "Amount", "Category", "Description")
        self.expenses_tree = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                         height=15)
        
        # Configure columns
        self.expenses_tree.heading("Date", text="📅 Date")
        self.expenses_tree.heading("Amount", text="💰 Amount")
        self.expenses_tree.heading("Category", text="📂 Category")
        self.expenses_tree.heading("Description", text="📝 Description")
        
        self.expenses_tree.column("Date", width=150)
        self.expenses_tree.column("Amount", width=100)
        self.expenses_tree.column("Category", width=120)
        self.expenses_tree.column("Description", width=200)
        
        self.expenses_tree.grid(row=0, column=0, sticky=tk.N+tk.S+tk.E+tk.W)
        self.expenses_tree.configure(cursor="hand2")
        
        # Scrollbar for expenses
        expenses_scrollbar = ttk.Scrollbar(table_frame, orient="vertical", 
                                          command=self.expenses_tree.yview)
        expenses_scrollbar.grid(row=0, column=1, sticky=tk.N+tk.S)
        self.expenses_tree.configure(yscrollcommand=expenses_scrollbar.set)
    
    def update_budget(self):
        """Update the monthly budget"""
        try:
            budget_amount = float(self.budget_var.get())
            if budget_amount < 0:
                messagebox.showerror("Error", "Budget amount cannot be negative")
                return
            
            self.budget["monthly_budget"] = budget_amount
            self.save_budget()
            self.update_dashboard()
            messagebox.showinfo("Success", "Budget updated successfully!")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for budget")
    
    def add_expense(self):
        """Add a new expense"""
        try:
            amount = float(self.amount_var.get())
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be positive")
                return
            
            category = self.category_var.get().strip()
            if not category:
                messagebox.showerror("Error", "Please select a category")
                return
            
            description = self.description_var.get().strip()
            if not description:
                description = f"{category} expense"
            
            # Parse date
            try:
                expense_date = datetime.strptime(self.date_var.get(), "%Y-%m-%d")
            except ValueError:
                expense_date = datetime.now()
            
            expense = {
                "date": expense_date.strftime("%Y-%m-%d %H:%M"),
                "amount": amount,
                "category": category,
                "description": description
            }
            
            self.expenses.append(expense)
            self.save_expenses()
            
            # Clear form
            self.clear_form()
            
            # Update displays
            self.update_dashboard()
            self.update_expenses_table()
            
            messagebox.showinfo("Success", "Expense added successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
    
    def clear_form(self):
        """Clear the add expense form"""
        self.amount_var.set("")
        self.description_var.set("")
        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
    
    def get_current_month_expenses(self) -> List[Dict]:
        """Get expenses for the current month"""
        current_month = datetime.now().strftime("%Y-%m")
        return [exp for exp in self.expenses 
                if exp["date"].startswith(current_month)]
    
    def calculate_spending_prediction(self) -> Dict:
        """Calculate spending prediction based on current expenses"""
        current_expenses = self.get_current_month_expenses()
        if not current_expenses:
            return {"total_spent": 0, "daily_average": 0, "predicted_monthly": 0, 
                   "overspend_date": None, "days_passed": 0}
        
        # Calculate total spent this month
        total_spent = sum(exp["amount"] for exp in current_expenses)
        
        # Calculate days passed in current month
        today = datetime.now()
        first_day = today.replace(day=1)
        days_passed = (today - first_day).days + 1
        
        # Calculate daily average
        daily_average = total_spent / days_passed if days_passed > 0 else 0
        
        # Predict monthly spending
        days_in_month = (today.replace(month=today.month % 12 + 1, day=1) - first_day).days
        predicted_monthly = daily_average * days_in_month
        
        # Calculate when budget will be exceeded
        monthly_budget = self.budget.get("monthly_budget", 0)
        overspend_date = None
        
        if monthly_budget > 0 and daily_average > 0:
            remaining_budget = monthly_budget - total_spent
            if remaining_budget < 0:
                overspend_date = "Already overspent!"
            else:
                days_until_overspend = remaining_budget / daily_average
                if days_until_overspend > 0:
                    overspend_date = (today + timedelta(days=int(days_until_overspend))).strftime("%B %d")
        
        return {
            "total_spent": total_spent,
            "daily_average": daily_average,
            "predicted_monthly": predicted_monthly,
            "overspend_date": overspend_date,
            "days_passed": days_passed
        }
    
    def update_dashboard(self):
        """Update the dashboard with current data"""
        # Update summary
        self.summary_text.delete(1.0, tk.END)
        
        monthly_budget = self.budget.get("monthly_budget", 0)
        prediction = self.calculate_spending_prediction()
        
        summary = f"💰 Monthly Budget: ${monthly_budget:,.2f}\n"
        summary += f"💸 Total Spent This Month: ${prediction['total_spent']:,.2f}\n"
        summary += f"📅 Days Passed: {prediction['days_passed']}\n"
        summary += f"📊 Daily Average: ${prediction['daily_average']:,.2f}\n"
        summary += f"🔮 Predicted Monthly Spending: ${prediction['predicted_monthly']:,.2f}\n\n"
        
        if monthly_budget > 0:
            remaining = monthly_budget - prediction['total_spent']
            summary += f"💵 Remaining Budget: ${remaining:,.2f}\n"
            
            # Update progress bar
            progress_percentage = (prediction['total_spent'] / monthly_budget) * 100
            self.progress_var.set(progress_percentage)
            
            # Update progress bar color and label
            if progress_percentage <= 50:
                self.progress_bar.configure(style='TProgressbar')
                self.progress_label.configure(text=f"✅ {progress_percentage:.1f}% Used")
            elif progress_percentage <= 80:
                self.progress_bar.configure(style='TProgressbar')
                self.progress_label.configure(text=f"⚠️ {progress_percentage:.1f}% Used")
            else:
                self.progress_bar.configure(style='TProgressbar')
                self.progress_label.configure(text=f"🚨 {progress_percentage:.1f}% Used")
            
            # Update alert message and background
            if prediction['overspend_date']:
                if prediction['overspend_date'] == "Already overspent!":
                    alert_msg = "🚨 You have already exceeded your budget!"
                    self.alert_label.configure(text=alert_msg)
                    self.dashboard_frame.configure(style='TFrame')
                else:
                    alert_msg = f"⚠️ At this rate, you will overspend your budget by {prediction['overspend_date']}"
                    self.alert_label.configure(text=alert_msg)
                    self.dashboard_frame.configure(style='TFrame')
            else:
                alert_msg = "✅ You're on track this month!"
                self.alert_label.configure(text=alert_msg)
                self.dashboard_frame.configure(style='TFrame')
        else:
            self.progress_var.set(0)
            self.progress_label.configure(text="No budget set")
            self.alert_label.configure(text="💡 Set a monthly budget to start tracking!")
        
        # Category breakdown
        current_expenses = self.get_current_month_expenses()
        if current_expenses:
            categories = {}
            for exp in current_expenses:
                cat = exp["category"]
                categories[cat] = categories.get(cat, 0) + exp["amount"]
            
            summary += f"\n📊 Category Breakdown:\n"
            for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
                percentage = (amount / prediction['total_spent'] * 100) if prediction['total_spent'] > 0 else 0
                summary += f"  {cat}: ${amount:,.2f} ({percentage:.1f}%)\n"
        
        self.summary_text.insert(1.0, summary)
        
        # Update charts
        self.update_pie_chart()
        self.update_bar_chart()
    
    def update_pie_chart(self):
        """Update the pie chart with current data"""
        self.pie_ax.clear()
        
        current_expenses = self.get_current_month_expenses()
        if not current_expenses:
            self.pie_ax.text(0.5, 0.5, 'No expenses yet', ha='center', va='center', 
                           transform=self.pie_ax.transAxes, fontsize=14, color='#FFFFFF', 
                           fontweight='bold', bbox=dict(boxstyle='round,pad=0.5', facecolor='#1a1a2e', alpha=0.8))
            self.pie_canvas.draw()
            return
        
        # Calculate category totals
        categories = {}
        for exp in current_expenses:
            cat = exp["category"]
            categories[cat] = categories.get(cat, 0) + exp["amount"]
        
        if not categories:
            return
        
        # Create pie chart with vibrant colors
        labels = list(categories.keys())
        sizes = list(categories.values())
        colors = ['#FF4757', '#2ED573', '#1E90FF', '#FFA502', '#FF6348', '#9C88FF', '#FF6B9D', '#FFD700']
        
        wedges, texts, autotexts = self.pie_ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                                   colors=colors[:len(labels)], startangle=90)
        
        # Style the chart with better contrast
        self.pie_ax.set_title('Category Breakdown', color='#FFFFFF', fontsize=14, fontweight='bold')
        
        # Style text with better visibility
        for text in texts:
            text.set_color('#FFFFFF')
            text.set_fontsize(11)
            text.set_fontweight('bold')
        for autotext in autotexts:
            autotext.set_color('#FFFFFF')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        self.pie_canvas.draw()
    
    def update_bar_chart(self):
        """Update the bar chart with weekly spending trends"""
        self.bar_ax.clear()
        
        # Get last 7 days of expenses
        today = datetime.now()
        week_data = []
        week_labels = []
        
        for i in range(7):
            date = today - timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            day_expenses = [exp for exp in self.expenses if exp["date"].startswith(date_str)]
            total = sum(exp["amount"] for exp in day_expenses)
            week_data.append(total)
            week_labels.append(date.strftime("%m/%d"))
        
        # Reverse to show oldest to newest
        week_data.reverse()
        week_labels.reverse()
        
        # Ensure we have some data to display
        if not week_data or max(week_data) == 0:
            self.bar_ax.text(0.5, 0.5, 'No spending data yet', ha='center', va='center', 
                           transform=self.bar_ax.transAxes, fontsize=14, color='#FFFFFF', 
                           fontweight='bold', bbox=dict(boxstyle='round,pad=0.5', facecolor='#1a1a2e', alpha=0.8))
            self.bar_canvas.draw()
            return
        
        # Create bar chart with vibrant, modern colors
        colors = ['#FF4757', '#2ED573', '#1E90FF', '#FFA502', '#FF6348', '#9C88FF', '#FF6B9D']
        bars = self.bar_ax.bar(week_labels, week_data, color=colors, alpha=0.9, edgecolor='white', linewidth=2)
        
        # Style the chart with better contrast
        self.bar_ax.set_title('Daily Spending (Last 7 Days)', color='#FFFFFF', fontsize=14, fontweight='bold')
        self.bar_ax.set_ylabel('Amount ($)', color='#FFFFFF', fontsize=12, fontweight='bold')
        self.bar_ax.set_xlabel('Date', color='#FFFFFF', fontsize=12, fontweight='bold')
        self.bar_ax.tick_params(colors='#FFFFFF', labelsize=11, width=2)
        
        # Set y-axis to start from 0 and add some padding
        max_value = max(week_data) if week_data else 1
        self.bar_ax.set_ylim(0, max_value * 1.1)
        
        # Add value labels on bars with better contrast
        for bar, value in zip(bars, week_data):
            if value > 0:
                height = bar.get_height()
                self.bar_ax.text(bar.get_x() + bar.get_width()/2, height + max_value*0.02,
                               f'${value:.0f}', ha='center', va='bottom', 
                               color='#FFFFFF', fontweight='bold', fontsize=10,
                               bbox=dict(boxstyle='round,pad=0.3', facecolor='#1a1a2e', alpha=0.8))
        
        # Style the axes with better visibility
        self.bar_ax.spines['bottom'].set_color('#FFFFFF')
        self.bar_ax.spines['left'].set_color('#FFFFFF')
        self.bar_ax.spines['top'].set_visible(False)
        self.bar_ax.spines['right'].set_visible(False)
        self.bar_ax.spines['bottom'].set_linewidth(2)
        self.bar_ax.spines['left'].set_linewidth(2)
        
        # Add grid for better readability
        self.bar_ax.grid(True, alpha=0.4, color='#FFFFFF', linestyle='--', linewidth=1)
        self.bar_ax.set_axisbelow(True)
        
        self.bar_canvas.draw()
    
    def update_expenses_table(self):
        """Update the expenses table"""
        for item in self.expenses_tree.get_children():
            self.expenses_tree.delete(item)
        
        # Show recent expenses (last 20)
        recent_expenses = sorted(self.expenses, key=lambda x: x["date"], reverse=True)[:20]
        for expense in recent_expenses:
            self.expenses_tree.insert("", "end", values=(
                expense["date"],
                f"${expense['amount']:,.2f}",
                expense["category"],
                expense["description"]
            ))

def main():
    root = tk.Tk()
    app = SmartBudgetTracker(root)
    root.mainloop()

if __name__ == "__main__":
    main()