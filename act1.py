import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Interest Calculator App")
window.geometry("400x400")

# Labels and entry fields
tk.Label(window, text="Principal Amount:").pack()
principal_entry = tk.Entry(window)
principal_entry.pack()

tk.Label(window, text="Rate of Interest (%):").pack()
rate_entry = tk.Entry(window)
rate_entry.pack()

tk.Label(window, text="Time (years):").pack()
time_entry = tk.Entry(window)
time_entry.pack()

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Functions to calculate interest
def calculate_simple():
    P = float(principal_entry.get())
    R = float(rate_entry.get())
    T = float(time_entry.get())
    SI = (P * R * T) / 100
    result_label.config(text=f"Simple Interest: ₹{SI:.2f}")

def calculate_compound():
    P = float(principal_entry.get())
    R = float(rate_entry.get())
    T = float(time_entry.get())
    CI = P * ((1 + R/100) ** T) - P
    result_label.config(text=f"Compound Interest: ₹{CI:.2f}")

def show_difference():
    P = float(principal_entry.get())
    R = float(rate_entry.get())
    T = float(time_entry.get())
    SI = (P * R * T) / 100
    CI = P * ((1 + R/100) ** T) - P
    diff = CI - SI
    result_label.config(text=f"Difference: ₹{diff:.2f}")

# Buttons
tk.Button(window, text="Calculate Simple Interest", command=calculate_simple).pack(pady=5)
tk.Button(window, text="Calculate Compound Interest", command=calculate_compound).pack(pady=5)
tk.Button(window, text="Show Difference", command=show_difference).pack(pady=5)

# Run the app
window.mainloop()
