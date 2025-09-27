from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import statistics

app = Flask(__name__)

# Data files
EXPENSES_FILE = "expenses.json"
BUDGET_FILE = "budget.json"

def load_expenses() -> List[Dict]:
    """Load expenses from JSON file"""
    if os.path.exists(EXPENSES_FILE):
        try:
            with open(EXPENSES_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_expenses(expenses: List[Dict]):
    """Save expenses to JSON file"""
    with open(EXPENSES_FILE, 'w') as f:
        json.dump(expenses, f, indent=2)

def load_budget() -> Dict:
    """Load budget settings from JSON file"""
    if os.path.exists(BUDGET_FILE):
        try:
            with open(BUDGET_FILE, 'r') as f:
                return json.load(f)
        except:
            return {"monthly_budget": 0, "categories": {}}
    return {"monthly_budget": 0, "categories": {}}

def save_budget(budget: Dict):
    """Save budget settings to JSON file"""
    with open(BUDGET_FILE, 'w') as f:
        json.dump(budget, f, indent=2)

def get_current_month_expenses(expenses: List[Dict]) -> List[Dict]:
    """Get expenses for the current month"""
    current_month = datetime.now().strftime("%Y-%m")
    return [exp for exp in expenses if exp["date"].startswith(current_month)]

def calculate_spending_prediction(expenses: List[Dict], budget: Dict) -> Dict:
    """Calculate spending prediction based on current expenses"""
    current_expenses = get_current_month_expenses(expenses)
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
    monthly_budget = budget.get("monthly_budget", 0)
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

def get_category_breakdown(expenses: List[Dict]) -> Dict:
    """Get category breakdown for current month"""
    current_expenses = get_current_month_expenses(expenses)
    categories = {}
    for exp in current_expenses:
        cat = exp["category"]
        categories[cat] = categories.get(cat, 0) + exp["amount"]
    return categories

def get_weekly_spending(expenses: List[Dict]) -> List[Dict]:
    """Get last 7 days of spending"""
    today = datetime.now()
    week_data = []
    
    for i in range(7):
        date = today - timedelta(days=i)
        date_str = date.strftime("%Y-%m-%d")
        day_expenses = [exp for exp in expenses if exp["date"].startswith(date_str)]
        total = sum(exp["amount"] for exp in day_expenses)
        week_data.append({
            "date": date.strftime("%m/%d"),
            "amount": total
        })
    
    return list(reversed(week_data))

@app.route('/')
def dashboard():
    """Main dashboard page"""
    expenses = load_expenses()
    budget = load_budget()
    prediction = calculate_spending_prediction(expenses, budget)
    category_breakdown = get_category_breakdown(expenses)
    weekly_spending = get_weekly_spending(expenses)
    
    return render_template('dashboard.html', 
                         budget=budget,
                         prediction=prediction,
                         category_breakdown=category_breakdown,
                         weekly_spending=weekly_spending)

@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():
    """Add expense page"""
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            category = request.form['category']
            description = request.form['description']
            date = request.form.get('date', datetime.now().strftime("%Y-%m-%d"))
            
            if amount <= 0:
                return jsonify({"error": "Amount must be positive"}), 400
            
            if not category:
                return jsonify({"error": "Please select a category"}), 400
            
            if not description:
                description = f"{category} expense"
            
            expense = {
                "date": f"{date} {datetime.now().strftime('%H:%M')}",
                "amount": amount,
                "category": category,
                "description": description
            }
            
            expenses = load_expenses()
            expenses.append(expense)
            save_expenses(expenses)
            
            return jsonify({"success": "Expense added successfully!"})
            
        except ValueError:
            return jsonify({"error": "Please enter a valid amount"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    
    return render_template('add_expense.html')

@app.route('/expenses')
def expenses():
    """Expenses list page"""
    expenses = load_expenses()
    # Show last 20 expenses
    recent_expenses = sorted(expenses, key=lambda x: x["date"], reverse=True)[:20]
    return render_template('expenses.html', expenses=recent_expenses)

@app.route('/update_budget', methods=['POST'])
def update_budget():
    """Update monthly budget"""
    try:
        budget_amount = float(request.json['budget'])
        if budget_amount < 0:
            return jsonify({"error": "Budget amount cannot be negative"}), 400
        
        budget = load_budget()
        budget["monthly_budget"] = budget_amount
        save_budget(budget)
        
        return jsonify({"success": "Budget updated successfully!"})
        
    except ValueError:
        return jsonify({"error": "Please enter a valid number for budget"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/dashboard_data')
def api_dashboard_data():
    """API endpoint for dashboard data"""
    expenses = load_expenses()
    budget = load_budget()
    prediction = calculate_spending_prediction(expenses, budget)
    category_breakdown = get_category_breakdown(expenses)
    weekly_spending = get_weekly_spending(expenses)
    
    return jsonify({
        "budget": budget,
        "prediction": prediction,
        "category_breakdown": category_breakdown,
        "weekly_spending": weekly_spending
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
