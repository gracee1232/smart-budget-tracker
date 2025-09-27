#!/usr/bin/env python3
"""
Test script for the enhanced Smart Budget Tracker app
"""

import sys
import os
import json
from datetime import datetime, timedelta

def test_data_files():
    """Test if data files exist and are readable"""
    print("Testing data files...")
    
    # Test budget.json
    if os.path.exists("budget.json"):
        try:
            with open("budget.json", 'r') as f:
                budget_data = json.load(f)
            print("✅ budget.json is readable")
            print(f"   Monthly budget: ${budget_data.get('monthly_budget', 0):,.2f}")
        except Exception as e:
            print(f"❌ Error reading budget.json: {e}")
    else:
        print("⚠️  budget.json not found")
    
    # Test expenses.json
    if os.path.exists("expenses.json"):
        try:
            with open("expenses.json", 'r') as f:
                expenses_data = json.load(f)
            print("✅ expenses.json is readable")
            print(f"   Total expenses: {len(expenses_data)}")
            
            # Show current month expenses
            current_month = datetime.now().strftime("%Y-%m")
            current_expenses = [exp for exp in expenses_data if exp["date"].startswith(current_month)]
            print(f"   Current month expenses: {len(current_expenses)}")
            
            if current_expenses:
                total_spent = sum(exp["amount"] for exp in current_expenses)
                print(f"   Total spent this month: ${total_spent:,.2f}")
                
        except Exception as e:
            print(f"❌ Error reading expenses.json: {e}")
    else:
        print("⚠️  expenses.json not found")

def test_imports():
    """Test if all required modules can be imported"""
    print("\nTesting imports...")
    
    try:
        import tkinter as tk
        print("✅ tkinter imported successfully")
    except ImportError as e:
        print(f"❌ tkinter import failed: {e}")
        return False
    
    try:
        from tkinter import ttk
        print("✅ tkinter.ttk imported successfully")
    except ImportError as e:
        print(f"❌ tkinter.ttk import failed: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("✅ matplotlib imported successfully")
    except ImportError as e:
        print(f"❌ matplotlib import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy imported successfully")
    except ImportError as e:
        print(f"❌ numpy import failed: {e}")
        return False
    
    return True

def test_app_creation():
    """Test if the app can be created without errors"""
    print("\nTesting app creation...")
    
    try:
        # Import the app class
        from budget_app import SmartBudgetTracker
        
        # Create a test root window (but don't show it)
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Create the app
        app = SmartBudgetTracker(root)
        print("✅ SmartBudgetTracker created successfully")
        
        # Test some basic functionality
        expenses = app.get_current_month_expenses()
        print(f"✅ Current month expenses retrieved: {len(expenses)}")
        
        prediction = app.calculate_spending_prediction()
        print(f"✅ Spending prediction calculated: ${prediction['total_spent']:,.2f}")
        
        # Clean up
        root.destroy()
        return True
        
    except Exception as e:
        print(f"❌ App creation failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Enhanced Smart Budget Tracker App")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Please install missing dependencies:")
        print("   pip install ttkbootstrap matplotlib numpy")
        return False
    
    # Test data files
    test_data_files()
    
    # Test app creation
    if test_app_creation():
        print("\n✅ All tests passed! The app should work correctly.")
        print("\n🚀 To run the app, execute: python budget_app.py")
        return True
    else:
        print("\n❌ App creation test failed.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
