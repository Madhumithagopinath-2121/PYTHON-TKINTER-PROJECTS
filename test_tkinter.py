import tkinter as tk

root = tk.Tk()
root.title("Tkinter Test Form")
root.geometry("300x200")

# Labels and Entries
tk.Label(root, text="Name:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Email:").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root, text="Phone:").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

# Simple Button
def show_data():
    print("Name:", name_entry.get())
    print("Email:", email_entry.get())
    print("Phone:", phone_entry.get())

tk.Button(root, text="Submit", command=show_data).pack(pady=10)

root.mainloop()
