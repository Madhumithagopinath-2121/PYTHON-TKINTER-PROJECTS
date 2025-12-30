import tkinter as tk
from tkinter import messagebox

expenses = []  # Store expense records

def add_expense():
    item = item_var.get()
    amount = amount_var.get()

    if not item or not amount:
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    expenses.append((item, amount))
    update_list()
    item_var.set("")
    amount_var.set("")

def update_list():
    expense_list.delete(0, tk.END)
    total = 0
    for item, amount in expenses:
        expense_list.insert(tk.END, f"{item} - ₹{amount:.2f}")
        total += amount
    total_label.config(text=f"Total: ₹{total:.2f}")

def clear_expenses():
    expenses.clear()
    update_list()

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x450")
root.config(bg="#f3f4f6")

tk.Label(root, text="Expense Tracker", font=("Arial", 16, "bold"), bg="#f3f4f6", fg="#333").pack(pady=10)

frame = tk.Frame(root, bg="#f3f4f6")+
frame.pack(pady=10)

item_var = tk.StringVar()
amount_var = tk.StringVar()

tk.Label(frame, text="Item:", bg="#f3f4f6").grid(row=0, column=0, pady=5, sticky="e")
tk.Entry(frame, textvariable=item_var, width=25).grid(row=0, column=1, pady=5)
tk.Label(frame, text="Amount (₹):", bg="#f3f4f6").grid(row=1, column=0, pady=5, sticky="e")
tk.Entry(frame, textvariable=amount_var, width=25).grid(row=1, column=1, pady=5)

tk.Button(root, text="Add Expense", command=add_expense, bg="#2196F3", fg="white", width=15).pack(pady=5)
tk.Button(root, text="Clear All", command=clear_expenses, bg="#e74c3c", fg="white", width=15).pack(pady=5)

expense_list = tk.Listbox(root, width=40, height=10)
expense_list.pack(pady=10)

total_label = tk.Label(root, text="Total: ₹0.00", font=("Arial", 12, "bold"), bg="#f3f4f6", fg="#333")
total_label.pack(pady=10)

tk.Button(root, text="Exit", command=root.destroy, bg="#555", fg="white", width=15).pack(pady=5)

root.mainloop()
