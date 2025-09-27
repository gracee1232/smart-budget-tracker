# Smart Budget Tracker

A Python-based budget application that not only tracks your expenses but also provides intelligent spending predictions to help you stay within your budget.

## Features

### Core Functionality
- **Expense Tracking**: Add and categorize your daily expenses
- **Budget Management**: Set and monitor your monthly budget
- **Spending Predictions**: Get forecasts on when you might overspend
- **Category Analysis**: See spending breakdown by category
- **Visual Interface**: Clean, easy-to-use GUI built with tkinter

### Smart Predictions
The app analyzes your spending patterns and provides:
- Daily spending averages
- Predicted monthly spending based on current trends
- **Overspend warnings**: "At this rate, you will overspend your budget by the 20th of the month"
- Real-time budget status updates

## Installation

### Requirements
- Python 3.6 or higher
- tkinter (usually included with Python)

### Setup
1. Clone or download the files
2. No additional packages required - uses only Python standard library

## Usage

### Quick Start
1. **Run the test setup** (optional):
   ```bash
   python test_budget_app.py
   ```
   This creates sample data to demonstrate the app's features.

2. **Start the application**:
   ```bash
   python budget_app.py
   ```

### Using the App

#### Setting Your Budget
1. Enter your monthly budget amount in the "Budget Settings" section
2. Click "Update Budget" to save

#### Adding Expenses
1. Fill in the expense details:
   - **Amount**: The cost of the expense
   - **Category**: Choose from predefined categories (Food, Transportation, Entertainment, Shopping, Bills, Other)
   - **Description**: Brief description of the expense
2. Click "Add Expense"

#### Understanding the Predictions
The app calculates several key metrics:
- **Daily Average**: Your average daily spending this month
- **Predicted Monthly**: Estimated total spending based on current trends
- **Overspend Date**: When you'll exceed your budget at current spending rate

### Example Scenarios

**Scenario 1: On Track**
- Budget: $2,000/month
- Spent: $800 in 10 days
- Daily average: $80
- Prediction: Will spend $2,400 this month
- Warning: "At this rate, you will overspend your budget by the 25th of the month"

**Scenario 2: Already Overspent**
- Budget: $1,500/month
- Spent: $1,600 in 15 days
- Warning: "⚠️ WARNING: You have already exceeded your budget!"

## Data Storage

The app automatically saves your data in JSON files:
- `expenses.json`: All your expense records
- `budget.json`: Your budget settings

Your data persists between sessions, so you can close and reopen the app without losing information.

## Features in Detail

### Expense Categories
- **Food**: Groceries, restaurants, coffee, etc.
- **Transportation**: Gas, public transit, rideshare, parking
- **Entertainment**: Movies, concerts, streaming services, games
- **Shopping**: Clothes, electronics, gifts, home goods
- **Bills**: Utilities, rent, insurance, subscriptions
- **Other**: Miscellaneous expenses

### Prediction Algorithm
The app uses a simple but effective prediction model:
1. Calculates your daily spending average from current month expenses
2. Projects this average across the entire month
3. Compares projected spending against your budget
4. Calculates the date when you'll exceed your budget

### Budget Alerts
- ✅ Green checkmark when you're on track
- ⚠️ Warning when you're projected to overspend
- 🚨 Alert when you've already exceeded your budget

## Customization

### Adding New Categories
You can modify the category list in the code by editing the `category_combo['values']` line in the `create_widgets()` method.

### Adjusting Prediction Sensitivity
The prediction algorithm can be customized by modifying the `calculate_spending_prediction()` method.

## Troubleshooting

### Common Issues
1. **App won't start**: Make sure you have Python 3.6+ installed
2. **Data not saving**: Check file permissions in the app directory
3. **GUI looks wrong**: Ensure tkinter is properly installed

### Data Recovery
If your data files become corrupted, you can:
1. Delete `expenses.json` and `budget.json`
2. Restart the app to create fresh files
3. Re-enter your budget and expenses

## Future Enhancements

Potential features for future versions:
- Multiple budget categories with individual limits
- Export data to CSV/Excel
- Charts and graphs for spending visualization
- Recurring expense tracking
- Goal setting and progress tracking
- Mobile app version
- Cloud sync capabilities

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.
