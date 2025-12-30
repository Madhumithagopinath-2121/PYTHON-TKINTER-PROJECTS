import tkinter as tk
from tkinter import messagebox

def convert_currency():
    try:
        amount = float(entry_amount.get())
        from_curr = from_var.get()
        to_curr = to_var.get()

        rates = {
            "USD": 1,
            "INR": 83.0,
            "EUR": 0.93,
            "JPY": 150.0
        }

        result = amount * (rates[to_curr] / rates[from_curr])
        messagebox.showinfo("Converted", f"{amount} {from_curr} = {result:.2f} {to_curr}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

root = tk.Tk()
root.title("Currency Converter")
root.geometry("350x250")

tk.Label(root, text="Currency Converter", font=("Arial", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Amount:").grid(row=0, column=0)
entry_amount = tk.Entry(frame, width=15)
entry_amount.grid(row=0, column=1, pady=5)

currencies = ["USD", "INR", "EUR", "JPY"]
from_var = tk.StringVar(value="USD")
to_var = tk.StringVar(value="INR")

tk.Label(frame, text="From:").grid(row=1, column=0)
tk.OptionMenu(frame, from_var, *currencies).grid(row=1, column=1, pady=5)
tk.Label(frame, text="To:").grid(row=2, column=0)
tk.OptionMenu(frame, to_var, *currencies).grid(row=2, column=1, pady=5)

tk.Button(root, text="Convert", command=convert_currency, bg="#2196F3", fg="white", width=15).pack(pady=10)

root.mainloop()
