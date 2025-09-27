#!/usr/bin/env python3
"""
Test script for the Budget App
This script demonstrates the app's functionality with sample data
"""

import json
import os
from datetime import datetime, timedelta
import random

def create_sample_data():
    """Create sample expense data for testing"""
    
    # Sample categories and descriptions
    categories = ["Food", "Transportation", "Entertainment", "Shopping", "Bills", "Other"]
    food_descriptions = ["Grocery shopping", "Restaurant", "Coffee", "Lunch", "Dinner"]
    transport_descriptions = ["Gas", "Uber", "Bus fare", "Parking", "Car maintenance"]
    entertainment_descriptions = ["Movie", "Concert", "Netflix", "Game", "Book"]
    shopping_descriptions = ["Clothes", "Electronics", "Gift", "Home goods", "Shoes"]
    bills_descriptions = ["Electricity", "Internet", "Phone", "Rent", "Insurance"]
    other_descriptions = ["Miscellaneous", "Emergency", "Donation", "Repair", "Service"]
    
    descriptions_map = {
        "Food": food_descriptions,
        "Transportation": transport_descriptions,
        "Entertainment": entertainment_descriptions,
        "Shopping": shopping_descriptions,
        "Bills": bills_descriptions,
        "Other": other_descriptions
    }
    
    # Generate expenses for the last 15 days
    expenses = []
    today = datetime.now()
    
    for i in range(15):
        date = today - timedelta(days=i)
        # Generate 1-3 expenses per day
        num_expenses = random.randint(1, 3)
        
        for j in range(num_expenses):
            category = random.choice(categories)
            description = random.choice(descriptions_map[category])
            
            # Generate realistic amounts based on category
            if category == "Food":
                amount = round(random.uniform(5, 50), 2)
            elif category == "Transportation":
                amount = round(random.uniform(10, 80), 2)
            elif category == "Entertainment":
                amount = round(random.uniform(8, 100), 2)
            elif category == "Shopping":
                amount = round(random.uniform(20, 200), 2)
            elif category == "Bills":
                amount = round(random.uniform(30, 300), 2)
            else:
                amount = round(random.uniform(5, 100), 2)
            
            expense = {
                "date": date.strftime("%Y-%m-%d %H:%M"),
                "amount": amount,
                "category": category,
                "description": description
            }
            expenses.append(expense)
    
    # Sort by date (oldest first)
    expenses.sort(key=lambda x: x["date"])
    
    return expenses

def create_sample_budget():
    """Create sample budget data"""
    return {
        "monthly_budget": 2000.00,
        "categories": {
            "Food": 500,
            "Transportation": 300,
            "Entertainment": 200,
            "Shopping": 400,
            "Bills": 600
        }
    }

def setup_test_environment():
    """Set up test environment with sample data"""
    print("Setting up test environment...")
    
    # Create sample expenses
    expenses = create_sample_data()
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)
    
    # Create sample budget
    budget = create_sample_budget()
    with open("budget.json", "w") as f:
        json.dump(budget, f, indent=2)
    
    print(f"Created {len(expenses)} sample expenses")
    print(f"Set monthly budget to ${budget['monthly_budget']:,.2f}")
    
    # Calculate some statistics
    total_spent = sum(exp["amount"] for exp in expenses)
    current_month_expenses = [exp for exp in expenses 
                             if exp["date"].startswith(datetime.now().strftime("%Y-%m"))]
    current_month_total = sum(exp["amount"] for exp in current_month_expenses)
    
    print(f"Total expenses in data: ${total_spent:,.2f}")
    print(f"Current month expenses: ${current_month_total:,.2f}")
    print(f"Remaining budget: ${budget['monthly_budget'] - current_month_total:,.2f}")

def cleanup_test_files():
    """Remove test files"""
    files_to_remove = ["expenses.json", "budget.json"]
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
            print(f"Removed {file}")

if __name__ == "__main__":
    print("Budget App Test Script")
    print("=" * 30)
    
    # Check if test files already exist
    if os.path.exists("expenses.json") or os.path.exists("budget.json"):
        response = input("Test files already exist. Replace them? (y/n): ")
        if response.lower() == 'y':
            cleanup_test_files()
            setup_test_environment()
        else:
            print("Using existing test files.")
    else:
        setup_test_environment()
    
    print("\nTest environment ready!")
    print("Run 'python budget_app.py' to start the application.")
    print("The app will load with sample data for testing.")
