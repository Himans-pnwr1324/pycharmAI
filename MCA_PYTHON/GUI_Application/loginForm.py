import tkinter as tk
from tkinter import messagebox

def login():
    messagebox.showinfo("Login", "Login Successful")

# Create main window
root = tk.Tk()
root.title("Login Form")
root.geometry("300x150")

# Username
tk.Label(root, text="Username:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=10)

# Password
tk.Label(root, text="Password:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry = tk.Entry(root, show="*")
entry.grid(row=1, column=1, padx=10, pady=10)

# Login Button
btn = tk.Button(root, text="Login", command=login, width=10)
btn.grid(row=2, column=1, padx=10, pady=20, sticky="w")

# Start the main loop
root.mainloop()