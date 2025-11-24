import tkinter as tk
from tkinter import messagebox

# Function to convert inches to centimeters
def convert():
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"Length in centimeters: {centimeters:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Main window
root = tk.Tk()
root.title("Inches to Centimeters Converter")
root.geometry("350x200")

# Widgets
title_label = tk.Label(root, text="Inches to Centimeters Converter", font=("Arial", 14))
title_label.pack(pady=10)

entry_label = tk.Label(root, text="Enter length in inches:")
entry_label.pack()

entry = tk.Entry(root, width=20)
entry.pack(pady=5)

convert_button = tk.Button(root, text="Convert", command=convert)
convert_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()