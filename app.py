import gradio as gr
import pandas as pd
from datetime import datetime

# List to store expenses
expenses = []

def add_expense(category, amount, date):
    """Add an expense and return confirmation message."""
    try:
        if not category or not amount or not date:
            return "⚠️ All fields are required!"
        
        # Convert amount to float
        amount = float(amount)

        # Validate date format
        datetime.strptime(date, "%Y-%m-%d")

        expenses.append({"Category": category, "Amount (Rs)": amount, "Date": date})
        return f"✅ Expense added: {category} - Rs {amount} on {date}"
    
    except ValueError:
        return "❌ Invalid date format! Use YYYY-MM-DD."

def get_expenses():
    """Show all recorded expenses in a structured table format."""
    if not expenses:
        return pd.DataFrame(columns=["Category", "Amount (Rs)", "Date"])

    return pd.DataFrame(expenses)

def get_total_expenses(date_or_month=""):
    """Get total expenses for a specific day, month, or all time."""
    if not expenses:
        return "ℹ️ No expenses recorded yet."

    if date_or_month:
        try:
            if len(date_or_month) == 10:  # YYYY-MM-DD
                datetime.strptime(date_or_month, "%Y-%m-%d")
                total = sum(exp['Amount (Rs)'] for exp in expenses if exp['Date'] == date_or_month)
                return f"💰 Total expenses on {date_or_month}: Rs {total}"
            elif len(date_or_month) == 7:  # YYYY-MM
                datetime.strptime(date_or_month, "%Y-%m")
                total = sum(exp['Amount (Rs)'] for exp in expenses if exp['Date'].startswith(date_or_month))
                return f"📆 Total expenses in {date_or_month}: Rs {total}"
            else:
                return "❌ Invalid date format! Use YYYY-MM-DD or YYYY-MM."
        except ValueError:
            return "❌ Invalid date format!"
    else:
        total = sum(exp['Amount (Rs)'] for exp in expenses)
        return f"💵 Total expenses for all time: Rs {total}"

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## 🏦 Budget Tracker")

    # Add Expense Section
    with gr.Row():
        category = gr.Textbox(label="Category", placeholder="E.g. Food, Transport")
        amount = gr.Number(label="Amount (Rs)", precision=2)
        date = gr.Textbox(label="Date (YYYY-MM-DD)", placeholder="YYYY-MM-DD")
        add_button = gr.Button("➕ Add Expense")
    
    add_output = gr.Textbox(label="Status")
    add_button.click(add_expense, inputs=[category, amount, date], outputs=add_output)

    # Show Expenses Section
    gr.Markdown("### 📜 Expense History")
    expenses_button = gr.Button("📜 Show Expenses")
    expenses_output = gr.DataFrame(headers=["Category", "Amount (Rs)", "Date"])
    expenses_button.click(get_expenses, outputs=expenses_output)

    # Get Total Expenses Section
    gr.Markdown("### 💰 Total Expenses Calculator")
    date_or_month_input = gr.Textbox(label="Enter Date (YYYY-MM-DD) or Month (YYYY-MM) to Get Total")
    total_button = gr.Button("💰 Get Total Expenses")
    total_output = gr.Textbox(label="Total Expenses")
    total_button.click(get_total_expenses, inputs=[date_or_month_input], outputs=total_output)

demo.launch()
