from tkinter import *
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.geometry('500x500')

num1_entry = tk.Entry(root)
num1_entry.pack(pady=10)

current_balance = 0.0
year = 1

def run_compound_loop():
    global current_balance, year
    
    current_balance = current_balance * 1.05
    formatted_balance = f"{current_balance:.2f}"
    
    user_wants_to_continue = messagebox.askyesno(
        f"Year {year}", 
        f"Your balance is now at {formatted_balance}\nDo you want to check the next year?"
    )
    
    if user_wants_to_continue:
        year += 1
        root.after(10, run_compound_loop)
    else:
        year = 1 

def error_check():
    global current_balance, year
    try:
        current_balance = float(num1_entry.get())
        year = 1
        num1_entry.delete(0, tk.END) 
        run_compound_loop()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number as your current value.")

check_label = tk.Label(
    root, 
    text="Please click the below button to add an interest rate of 5% value to your account per year compounding",
    wraplength=400
)
check_label.pack(pady=10)

check_button = tk.Button(root, command=error_check, text="Click to begin")
check_button.pack(pady=10)

root.mainloop()