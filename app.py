# Install required libraries (if not installed)
import gradio as gr
import pandas as pd
from datetime import datetime

# Lists to store expenses
current_expenses = []  # Active tracking session
past_expenses = []  # Stores old expense records

def add_expense(category, amount, date):
    """Add an expense and return confirmation message."""
    try:
        if not category or not amount or not date:
            return "⚠️ All fields are required!"

        # Convert amount to float
        amount = float(amount)

        # Validate date format
        datetime.strptime(date, "%Y-%m-%d")

        current_expenses.append({"Category": category, "Amount (Rs)": amount, "Date": date})
        return f"✅ Expense added: {category} - Rs {amount} on {date}"

    except ValueError:
        return "❌ Invalid date format! Use YYYY-MM-DD."

def get_expenses():
    """Show all recorded expenses in a structured table format."""
    if not current_expenses:
        return pd.DataFrame(columns=["Category", "Amount (Rs)", "Date"])
    return pd.DataFrame(current_expenses)

def get_total_expenses(date_or_month=""):
    """Get total expenses for a specific day, month, or all time."""
    if not current_expenses:
        return "ℹ️ No expenses recorded yet."

    if date_or_month:
        try:
            if len(date_or_month) == 10:  # YYYY-MM-DD
                datetime.strptime(date_or_month, "%Y-%m-%d")
                total = sum(exp['Amount (Rs)'] for exp in current_expenses if exp['Date'] == date_or_month)
                return f"💰 Total expenses on {date_or_month}: Rs {total}"
            elif len(date_or_month) == 7:  # YYYY-MM
                datetime.strptime(date_or_month, "%Y-%m")
                total = sum(exp['Amount (Rs)'] for exp in current_expenses if exp['Date'].startswith(date_or_month))
                return f"📆 Total expenses in {date_or_month}: Rs {total}"
            else:
                return "❌ Invalid date format! Use YYYY-MM-DD or YYYY-MM."
        except ValueError:
            return "❌ Invalid date format!"
    else:
        total = sum(exp['Amount (Rs)'] for exp in current_expenses)
        return f"💵 Total expenses for all time: Rs {total}"

def reset_expenses():
    """Move current expenses to past expenses and reset tracking."""
    global current_expenses, past_expenses
    if current_expenses:
        past_expenses.append({"Session": len(past_expenses) + 1, "Expenses": current_expenses.copy()})
        current_expenses.clear()
        return "✅ New tracking session started! Old expenses are saved."
    return "⚠️ No expenses to save!"

def show_past_expenses():
    """Show all past expense sessions."""
    if not past_expenses:
        return "ℹ️ No past records available."

    records = []
    for session in past_expenses:
        session_num = session["Session"]
        total = sum(exp['Amount (Rs)'] for exp in session["Expenses"])
        records.append(f"📂 Session {session_num}: Rs {total} spent.")

    return "\n".join(records)

def delete_past_expenses(session_number):
    """Delete a specific past expense session."""
    global past_expenses
    try:
        session_number = int(session_number)
        for i, session in enumerate(past_expenses):
            if session["Session"] == session_number:
                del past_expenses[i]
                return f"🗑️ Deleted session {session_number} successfully!"
        return "⚠️ Session not found!"
    except ValueError:
        return "❌ Invalid session number!"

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

    # Reset Expenses Section
    gr.Markdown("### 🔄 Start a New Expense Track")
    reset_button = gr.Button("🔄 Start New Tracking Session")
    reset_output = gr.Textbox(label="Reset Status")
    reset_button.click(reset_expenses, outputs=reset_output)

    # Show Past Records Section
    gr.Markdown("### 📁 View Past Expense Sessions")
    past_button = gr.Button("📁 Show Past Records")
    past_output = gr.Textbox(label="Past Expense Records", interactive=False)
    past_button.click(show_past_expenses, outputs=past_output)

    # Delete Past Records Section
    gr.Markdown("### 🗑️ Delete Past Expense Sessions")
    delete_input = gr.Textbox(label="Enter Session Number to Delete")
    delete_button = gr.Button("🗑️ Delete Session")
    delete_output = gr.Textbox(label="Delete Status")
    delete_button.click(delete_past_expenses, inputs=[delete_input], outputs=delete_output)

# Launch the app
demo.launch()
