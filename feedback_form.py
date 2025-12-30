import tkinter as tk
from tkinter import messagebox

def submit_feedback():
    name = name_var.get()
    dept = dept_var.get()
    event = event_var.get()
    rating = rating_var.get()
    comments = comment_box.get("1.0", "end-1c")

    if not (name and dept and event and rating):
        messagebox.showerror("Error", "Please fill all required fields!")
        return

    feedback_summary = f"""
    --- Feedback Submitted ---
    Name: {name}
    Department: {dept}
    Event: {event}
    Rating: {rating}/5
    Comments: {comments if comments else 'N/A'}
    """

    messagebox.showinfo("Feedback Submitted", feedback_summary)
    clear_form()

def clear_form():
    name_var.set("")
    dept_var.set("")
    event_var.set("")
    rating_var.set("")
    comment_box.delete("1.0", "end")

root = tk.Tk()
root.title("Event Feedback Form")
root.geometry("450x500")
root.config(bg="#f3f4f6")

tk.Label(root, text="Event Feedback Form", font=("Arial", 16, "bold"), bg="#f3f4f6", fg="#333").pack(pady=10)

frame = tk.Frame(root, bg="#f3f4f6")
frame.pack(pady=10)

name_var = tk.StringVar()
dept_var = tk.StringVar()
event_var = tk.StringVar()
rating_var = tk.StringVar()

fields = [
    ("Name*", name_var),
    ("Department*", dept_var),
    ("Event Name*", event_var)
]

for i, (label, var) in enumerate(fields):
    tk.Label(frame, text=label, bg="#f3f4f6").grid(row=i, column=0, pady=5, sticky="e")
    tk.Entry(frame, textvariable=var, width=30).grid(row=i, column=1, pady=5)

tk.Label(frame, text="Rating (1-5)*", bg="#f3f4f6").grid(row=3, column=0, pady=5, sticky="e")
tk.OptionMenu(frame, rating_var, "1", "2", "3", "4", "5").grid(row=3, column=1, pady=5)

tk.Label(root, text="Comments (Optional):", bg="#f3f4f6").pack(pady=(10, 0))
comment_box = tk.Text(root, width=40, height=5)
comment_box.pack(pady=5)

tk.Button(root, text="Submit Feedback", command=submit_feedback, bg="#2196F3", fg="white", width=18).pack(pady=10)
tk.Button(root, text="Clear", command=clear_form, bg="#FFA500", fg="white", width=18).pack(pady=5)
tk.Button(root, text="Exit", command=root.destroy, bg="#e74c3c", fg="white", width=18).pack(pady=5)

root.mainloop()
