import tkinter as tk
from tkinter import messagebox

def check_login():
    username = user_var.get()
    password = pass_var.get()

    if username == "admin" and password == "12345":
        messagebox.showinfo("Login Successful", "Welcome, Admin!")
    else:
        messagebox.showerror("Error", "Invalid Username or Password")

root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")

tk.Label(root, text="Login Page", font=("Arial", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

user_var = tk.StringVar()
pass_var = tk.StringVar()

tk.Label(frame, text="Username:").grid(row=0, column=0, pady=5)
tk.Entry(frame, textvariable=user_var).grid(row=0, column=1, pady=5)
tk.Label(frame, text="Password:").grid(row=1, column=0, pady=5)
tk.Entry(frame, textvariable=pass_var, show="*").grid(row=1, column=1, pady=5)

tk.Button(root, text="Login", command=check_login, bg="#4CAF50", fg="white", width=15).pack(pady=10)

root.mainloop()
