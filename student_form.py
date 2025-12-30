import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = name_var.get()
    reg = reg_var.get()
    dept = dept_var.get()
    year = year_var.get()
    email = email_var.get()

    if not (name and reg and dept and year and email):
        messagebox.showerror("Error", "All fields are required!")
    else:
        messagebox.showinfo("Form Submitted",
                            f"Name: {name}\nReg No: {reg}\nDept: {dept}\nYear: {year}\nEmail: {email}")

root = tk.Tk()
root.title("Student Information Form")
root.geometry("400x400")
root.config(bg="#f3f4f6")

tk.Label(root, text="Student Information Form", font=("Arial", 16, "bold"), bg="#f3f4f6", fg="#333").pack(pady=10)

frame = tk.Frame(root, bg="#f3f4f6")
frame.pack(pady=10)

name_var = tk.StringVar()
reg_var = tk.StringVar()
dept_var = tk.StringVar()
year_var = tk.StringVar()
email_var = tk.StringVar()

fields = [
    ("Name:", name_var),
    ("Register No:", reg_var),
    ("Department:", dept_var),
    ("Year:", year_var),
    ("Email:", email_var)
]

for i, (label, var) in enumerate(fields):
    tk.Label(frame, text=label, bg="#f3f4f6").grid(row=i, column=0, pady=5, sticky="e")
    tk.Entry(frame, textvariable=var, width=25).grid(row=i, column=1, pady=5)

tk.Button(root, text="Submit", command=submit_form, bg="#4CAF50", fg="white", width=15).pack(pady=20)
tk.Button(root, text="Exit", command=root.destroy, bg="#e74c3c", fg="white", width=15).pack()

root.mainloop()
