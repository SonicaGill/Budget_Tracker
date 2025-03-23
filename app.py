import gradio as gr
from datetime import datetime

# List to store expenses
expenses = []

def add_expense(category, amount, date):
    """Add an expense and return confirmation message."""
    if not category or not amount or not date:
        return "All fields are required!"

    expenses.append({"category": category, "amount": amount, "date": date})
    return f"Expense added: {category} - Rs{amount} on {date}"

def get_expenses():
    """Show all recorded expenses in a readable format."""
    if not expenses:
        return "No expenses recorded yet."

    return "\n".join([f"{i+1}. {exp['category']} - Rs{exp['amount']} on {exp['date']}" for i, exp in enumerate(expenses)])

def get_total_expenses(date_or_month=""):
    """Get total expenses for a specific day, month, or all time."""
    if not expenses:
        return "No expenses recorded yet."

    if date_or_month:
        if len(date_or_month) == 10:  # If user enters full date (YYYY-MM-DD)
            total = sum(exp['amount'] for exp in expenses if exp['date'] == date_or_month)
            return f"Total expenses on {date_or_month}: Rs{total}"
        elif len(date_or_month) == 7:  # If user enters month only (YYYY-MM)
            total = sum(exp['amount'] for exp in expenses if exp['date'].startswith(date_or_month))
            return f"Total expenses in {date_or_month}: Rs{total}"
        else:
            return "Invalid date format! Use YYYY-MM-DD for a day or YYYY-MM for a month."
    else:
        total = sum(exp['amount'] for exp in expenses)
        return f"Total expenses for all time: Rs{total}"

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## Budget Tracker")

    # Add Expense Section
    category = gr.Textbox(label="Category")
    amount = gr.Number(label="Amount (Rs)")
    date = gr.Textbox(label="Date (YYYY-MM-DD)")
    add_button = gr.Button("Add Expense")
    add_output = gr.Textbox(label="Added Expense")
    add_button.click(add_expense, inputs=[category, amount, date], outputs=add_output)

    # Show Expenses Section
    expenses_button = gr.Button("Show Expenses")
    expenses_output = gr.Textbox(label="All Expenses")
    expenses_button.click(get_expenses, outputs=expenses_output)

    # Get Total Expenses Section
    date_or_month_input = gr.Textbox(label="Enter Date (YYYY-MM-DD) or Month (YYYY-MM) to Get Total")
    total_button = gr.Button("Get Total Expenses")
    total_output = gr.Textbox(label="Total Expenses")
    total_button.click(get_total_expenses, inputs=[date_or_month_input], outputs=total_output)

demo.launch()
