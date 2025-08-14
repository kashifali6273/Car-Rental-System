
import tkinter as tk
from tkinter import messagebox
import json
import os

USER_FILE = "users.json"

# Load users from file
def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return []

# Save users to file
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

# Login function
def login():
    email = email_entry.get()
    password = password_entry.get()

    users = load_users()
    for user in users:
        if user["email"] == email and user["password"] == password:
            messagebox.showinfo("Login Success", f"Welcome {user['role'].capitalize()}!")
            root.destroy()
            open_dashboard(user)
            return
    messagebox.showerror("Login Failed", "Invalid email or password")

# Register function
def register():
    name = name_entry.get()
    email = email_entry.get()
    password = reg_password_entry.get()
    license_number = license_entry.get()

    if not name or not email or not password or not license_number:
        messagebox.showerror("Error", "All fields are required!")
        return

    users = load_users()
    for user in users:
        if user["email"] == email:
            messagebox.showerror("Error", "User already exists!")
            return

    new_user = {
        "user_id": f"C{len(users)+1:03}",
        "name": name,
        "email": email,
        "password": password,
        "license_number": license_number,
        "role": "customer"
    }
    users.append(new_user)
    save_users(users)
    messagebox.showinfo("Success", "Registration successful. You can now log in.")
    reg_window.destroy()

# Open registration form
def open_register():
    global reg_window, name_entry, email_entry, reg_password_entry, license_entry
    reg_window = tk.Toplevel(root)
    reg_window.title("Register")

    tk.Label(reg_window, text="Full Name:").grid(row=0, column=0)
    name_entry = tk.Entry(reg_window)
    name_entry.grid(row=0, column=1)

    tk.Label(reg_window, text="Email:").grid(row=1, column=0)
    email_entry = tk.Entry(reg_window)
    email_entry.grid(row=1, column=1)

    tk.Label(reg_window, text="Password:").grid(row=2, column=0)
    reg_password_entry = tk.Entry(reg_window, show="*")
    reg_password_entry.grid(row=2, column=1)

    tk.Label(reg_window, text="License No.:").grid(row=3, column=0)
    license_entry = tk.Entry(reg_window)
    license_entry.grid(row=3, column=1)

    tk.Button(reg_window, text="Register", command=register).grid(row=4, column=0, columnspan=2, pady=10)

# Dashboard after login
def open_dashboard(user):
    dash = tk.Tk()
    dash.title(f"{user['role'].capitalize()} Dashboard")

    if user['role'] == "admin":
        tk.Label(dash, text="Welcome Admin", font=("Arial", 16)).pack(pady=20)
        # Future: Add admin options here
    else:
        tk.Label(dash, text=f"Welcome {user['name']}", font=("Arial", 16)).pack(pady=20)
        # Future: Add customer options here

    dash.mainloop()

# === GUI START ===
root = tk.Tk()
root.title("Car Rental System - Login")

tk.Label(root, text="Email:").grid(row=0, column=0)
email_entry = tk.Entry(root)
email_entry.grid(row=0, column=1)

tk.Label(root, text="Password:").grid(row=1, column=0)
password_entry = tk.Entry(root, show="*")
password_entry.grid(row=1, column=1)

tk.Button(root, text="Login", command=login).grid(row=2, column=0, pady=10)
tk.Button(root, text="Register", command=open_register).grid(row=2, column=1, pady=10)

root.mainloop()
