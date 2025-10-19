import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        time = float(time_entry.get())
        rate = float(rate_entry.get())

        # Calculate Simple Interest
        simple_interest = (principal * time * rate) / 100
        
        # Calculate Compound Interest
        compound_interest = principal * ((1 + rate/100) ** time - 1)

        # Display results
        simple_result.config(text=f"Simple Interest: ${simple_interest:.2f}")
        compound_result.config(text=f"Compound Interest: ${compound_interest:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values")

# Create main window
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x500")

# Create and place widgets
frame = ttk.Frame(root, padding="20")
frame.grid(row=0, column=0)

# Principal Amount
ttk.Label(frame, text="Principal Amount ($):").grid(row=0, column=0, pady=5)
principal_entry = ttk.Entry(frame)
principal_entry.grid(row=0, column=1, pady=5)

# Time Period
ttk.Label(frame, text="Time (years):").grid(row=1, column=0, pady=5)
time_entry = ttk.Entry(frame)
time_entry.grid(row=1, column=1, pady=5)

# Interest Rate
ttk.Label(frame, text="Interest Rate (%):").grid(row=2, column=0, pady=5)
rate_entry = ttk.Entry(frame)
rate_entry.grid(row=2, column=1, pady=5)

# Calculate Button
calculate_btn = ttk.Button(frame, text="Calculate", command=calculate_interest)
calculate_btn.grid(row=3, column=0, columnspan=2, pady=20)

# Results Labels
simple_result = ttk.Label(frame, text="Simple Interest: $0.00")
simple_result.grid(row=4, column=0, columnspan=2, pady=5)

compound_result = ttk.Label(frame, text="Compound Interest: $0.00")
compound_result.grid(row=5, column=0, columnspan=2, pady=5)

root.mainloop()