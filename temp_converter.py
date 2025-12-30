import tkinter as tk
from tkinter import messagebox
import sys

def convert_temp():
    try:
        temp = float(entry_temp.get())
        choice = temp_type.get()

        if choice == "Celsius to Fahrenheit":
            result = (temp * 9/5) + 32
            messagebox.showinfo("Result", f"{temp}°C = {result:.2f}°F")
        elif choice == "Fahrenheit to Celsius":
            result = (temp - 32) * 5/9
            messagebox.showinfo("Result", f"{temp}°F = {result:.2f}°C")
        else:
            messagebox.showerror("Error", "Please select a conversion type")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid temperature value")

def start_gui():
    global root, entry_temp, temp_type
    print("DEBUG: Creating Tkinter root...")        # debug
    root = tk.Tk()
    print("DEBUG: Root created")                    # debug
    root.title("Temperature Converter")
    root.geometry("350x250")

    tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold")).pack(pady=10)

    frame = tk.Frame(root)
    frame.pack(pady=10)

    tk.Label(frame, text="Enter Temperature:").grid(row=0, column=0, pady=5)
    entry_temp = tk.Entry(frame, width=15)
    entry_temp.grid(row=0, column=1, pady=5)

    temp_type = tk.StringVar(value="Select Conversion")
    tk.Label(frame, text="Convert:").grid(row=1, column=0, pady=5)
    options = ["Celsius to Fahrenheit", "Fahrenheit to Celsius"]
    tk.OptionMenu(frame, temp_type, *options).grid(row=1, column=1, pady=5)

    tk.Button(root, text="Convert", command=convert_temp, bg="#2196F3", fg="white", width=15).pack(pady=15)

    print("DEBUG: Entering mainloop...")            # debug
    root.mainloop()
    print("DEBUG: Mainloop ended")                  # debug

def console_fallback():
    print("\nGUI failed to start. Running fallback console converter.")
    while True:
        try:
            choice = input("Type 1 for C→F or 2 for F→C (or q to quit): ").strip()
            if choice.lower() == 'q':
                print("Goodbye!")
                break
            if choice not in ('1','2'):
                print("Invalid choice.")
                continue
            val = float(input("Enter temperature: ").strip())
            if choice == '1':
                print(f"{val}°C = {(val * 9/5) + 32:.2f}°F")
            else:
                print(f"{val}°F = {(val - 32) * 5/9:.2f}°C")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    print("DEBUG: Script started. Python version:", sys.version.splitlines()[0])
    # Try to start GUI; if it fails, show the exception and run console fallback
    try:
        start_gui()
    except Exception as e:
        print("ERROR: Exception while starting GUI:", repr(e))
        # Try to detect Tcl/Tk availability
        try:
            import tkinter
            print("DEBUG: tkinter module imported OK.")
        except Exception as imp_e:
            print("ERROR: Could not import tkinter:", repr(imp_e))
        console_fallback()
