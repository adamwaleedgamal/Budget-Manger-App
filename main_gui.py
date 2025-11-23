import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import datetime
import json
import os

# ==============================
# Data File Setup
# ==============================
DATA_FILE = "data.json"

def load_data():
    """Load transaction data from JSON file."""
    if not os.path.exists(DATA_FILE):
        return {"transactions": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    """Save transaction data to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ==============================
# Transaction Functions
# ==============================
def add_transaction(t_type):
    """Add income or expense transaction."""
    category = category_entry.get()
    amount = amount_entry.get()

    if not category or not amount:
        messagebox.showerror("Error", "Please enter category and amount!")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    data = load_data()
    data["transactions"].append({
        "type": t_type,
        "category": category,
        "amount": amount
    })
    save_data(data)
    messagebox.showinfo("Success", f"{t_type.capitalize()} added!")

    # Insert into table view
    tree.insert("", "end", values=(t_type.capitalize(), category, amount))
    # Clear input fields
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def delete_selected():
    """Delete selected transaction from table and data file."""
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "No transaction selected!")
        return

    data = load_data()
    for sel in selected:
        values = tree.item(sel, "values")
        t_type, category, amount = values
        amount = float(amount)
        # Remove matching transaction from data
        for t in data["transactions"]:
            if t["type"] == t_type.lower() and t["category"] == category and t["amount"] == amount:
                data["transactions"].remove(t)
                break
        tree.delete(sel)

    save_data(data)
    messagebox.showinfo("Success", "Selected transaction deleted!")

def show_balance():
    """Show total income, expense, and balance."""
    data = load_data()
    income = sum(t["amount"] for t in data["transactions"] if t["type"] == "income")
    expense = sum(t["amount"] for t in data["transactions"] if t["type"] == "expense")
    messagebox.showinfo("Balance", f"Total Income: {income}\nTotal Expense: {expense}\nBalance: {income - expense}")

def show_report():
    """Show detailed report including expenses by category."""
    data = load_data()
    income = sum(t["amount"] for t in data["transactions"] if t["type"] == "income")
    expense = sum(t["amount"] for t in data["transactions"] if t["type"] == "expense")

    categories = {}
    for t in data["transactions"]:
        if t["type"] == "expense":
            categories[t["category"]] = categories.get(t["category"], 0) + t["amount"]

    report = f"===== Budget Report =====\nIncome: {income}\nExpense: {expense}\nBalance: {income - expense}\n\nExpenses by Category:\n"
    for cat, amt in categories.items():
        report += f"- {cat}: {amt}\n"

    messagebox.showinfo("Report", report)

# ==============================
# Main Window
# ==============================
root = tk.Tk()
root.title("Budget App")
root.geometry("700x600")
root.config(bg="#f6f6f6")

# ==============================
# Load Background Image
# ==============================
try:
    image_path = "bg.png"  # Your background image
    bg_img = Image.open(image_path)
    bg_img = bg_img.resize((700, 600))
    bg_img = ImageTk.PhotoImage(bg_img)

    bg_label = tk.Label(root, image=bg_img)
    bg_label.image = bg_img
    bg_label.place(x=0, y=0)
except Exception as e:
    print("Background image error:", e)

# ==============================
# Date Label
# ==============================
date_label = tk.Label(root, text=f"Date: {datetime.date.today().strftime('%Y-%m-%d')}",
                      font=("Arial", 12), bg="#f6f6f6")
date_label.place(x=20, y=20)

# ==============================
# Category Input
# ==============================
category_label = tk.Label(root, text="Category:", font=("Arial", 12), bg="#f6f6f6")
category_label.place(x=20, y=60)
category_entry = tk.Entry(root, width=40, font=("Arial", 12))
category_entry.place(x=120, y=60)

# ==============================
# Amount Input
# ==============================
amount_label = tk.Label(root, text="Amount:", font=("Arial", 12), bg="#f6f6f6")
amount_label.place(x=20, y=100)
amount_entry = tk.Entry(root, width=20, font=("Arial", 12))
amount_entry.place(x=120, y=100)

# ==============================
# Buttons
# ==============================
tk.Button(root, text="Add Income", width=15, bg="#4caf50", fg="white",
          command=lambda: add_transaction("income")).place(x=20, y=150)

tk.Button(root, text="Add Expense", width=15, bg="#f44336", fg="white",
          command=lambda: add_transaction("expense")).place(x=160, y=150)

tk.Button(root, text="Show Balance", width=15, bg="#2196f3", fg="white",
          command=show_balance).place(x=300, y=150)

tk.Button(root, text="Show Report", width=15, bg="#ff9800", fg="white",
          command=show_report).place(x=440, y=150)

tk.Button(root, text="Delete Selected", width=15, bg="#9c27b0", fg="white",
          command=delete_selected).place(x=580, y=150)

# ==============================
# Table View
# ==============================
tree = ttk.Treeview(root, columns=("Type", "Category", "Amount"), show="headings", height=15)
tree.heading("Type", text="Type")
tree.heading("Category", text="Category")
tree.heading("Amount", text="Amount")

tree.column("Type", width=100)
tree.column("Category", width=300)
tree.column("Amount", width=120)

tree.place(x=50, y=200)

# ==============================
# Run App
# ==============================
root.mainloop()
