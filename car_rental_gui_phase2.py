
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

USER_FILE = "users.json"
VEHICLE_FILE = "vehicles.json"
RENTAL_FILE = "rentals.json"
RENTAL_HISTORY_FILE = "rental_history.json"

# ===== File Operations =====
def load_json(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []

def save_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

# ===== Login & Register =====
def login():
    email = email_entry.get()
    password = password_entry.get()
    users = load_json(USER_FILE)

    for user in users:
        if user["email"] == email and user["password"] == password:
            messagebox.showinfo("Login Success", f"Welcome {user['role'].capitalize()}!")
            root.destroy()
            open_dashboard(user)
            return
    messagebox.showerror("Login Failed", "Invalid email or password")

def register():
    name = name_entry.get()
    email = email_entry.get()
    password = reg_password_entry.get()
    license_number = license_entry.get()

    if not name or not email or not password or not license_number:
        messagebox.showerror("Error", "All fields are required!")
        return

    users = load_json(USER_FILE)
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
    save_json(USER_FILE, users)
    messagebox.showinfo("Success", "Registration successful.")
    reg_window.destroy()

def open_register():
    global reg_window, name_entry, email_entry, reg_password_entry, license_entry
    reg_window = tk.Toplevel(root)
    reg_window.title("Register")

    tk.Label(reg_window, text="Name:").grid(row=0, column=0)
    name_entry = tk.Entry(reg_window)
    name_entry.grid(row=0, column=1)

    tk.Label(reg_window, text="Email:").grid(row=1, column=0)
    email_entry = tk.Entry(reg_window)
    email_entry.grid(row=1, column=1)

    tk.Label(reg_window, text="Password:").grid(row=2, column=0)
    reg_password_entry = tk.Entry(reg_window, show="*")
    reg_password_entry.grid(row=2, column=1)

    tk.Label(reg_window, text="License #:").grid(row=3, column=0)
    license_entry = tk.Entry(reg_window)
    license_entry.grid(row=3, column=1)

    tk.Button(reg_window, text="Register", command=register).grid(row=4, column=0, columnspan=2)

# ===== Admin Dashboard =====
def admin_dashboard(admin):
    dash = tk.Tk()
    dash.title("Admin Dashboard")

    def view_all_vehicles():
        top = tk.Toplevel(dash)
        top.title("All Vehicles")
        vehicles = load_json(VEHICLE_FILE)
        for v in vehicles:
            tk.Label(top, text=f"{v['vehicle_id']}: {v['make']} {v['model']} - {'Available' if v['is_available'] else 'Rented'}").pack()

    def add_vehicle():
        make = simpledialog.askstring("Make", "Enter Make:")
        model = simpledialog.askstring("Model", "Enter Model:")
        vehicle_id = f"V{len(load_json(VEHICLE_FILE)) + 1:03}"
        vehicle = {
            "vehicle_id": vehicle_id,
            "make": make,
            "model": model,
            "is_available": True
        }
        vehicles = load_json(VEHICLE_FILE)
        vehicles.append(vehicle)
        save_json(VEHICLE_FILE, vehicles)
        messagebox.showinfo("Added", "Vehicle added successfully.")

    def view_customers():
        top = tk.Toplevel(dash)
        top.title("All Customers")
        users = load_json(USER_FILE)
        for u in users:
            if u["role"] == "customer":
                tk.Label(top, text=f"{u['user_id']} - {u['name']} | {u['email']}").pack()

    def view_rentals():
        top = tk.Toplevel(dash)
        top.title("Active Rentals")
        rentals = load_json(RENTAL_FILE)
        for r in rentals:
            tk.Label(top, text=f"{r['rental_id']}: {r['customer_name']} -> {r['vehicle']}").pack()

    def view_booking_history():
        top = tk.Toplevel(dash)
        top.title("Booking History")
        history = load_json(RENTAL_HISTORY_FILE)
        for h in history:
            tk.Label(top, text=f"{h['rental_id']} | {h['customer_name']} | {h['vehicle']} | {h['days']} days").pack()

    tk.Label(dash, text="Admin Panel", font=("Arial", 16)).pack(pady=10)
    tk.Button(dash, text="View Vehicles", command=view_all_vehicles).pack(pady=2)
    tk.Button(dash, text="Add Vehicle", command=add_vehicle).pack(pady=2)
    tk.Button(dash, text="View Customers", command=view_customers).pack(pady=2)
    tk.Button(dash, text="View Rentals", command=view_rentals).pack(pady=2)
    tk.Button(dash, text="View Booking History", command=view_booking_history).pack(pady=2)
    tk.Button(dash, text="Logout", command=dash.destroy).pack(pady=5)

# ===== Customer Dashboard =====
def customer_dashboard(customer):
    dash = tk.Tk()
    dash.title("Customer Dashboard")

    def view_available():
        top = tk.Toplevel(dash)
        top.title("Available Vehicles")
        vehicles = load_json(VEHICLE_FILE)
        for v in vehicles:
            if v["is_available"]:
                tk.Label(top, text=f"{v['vehicle_id']} - {v['make']} {v['model']}").pack()

    def rent_vehicle():
        vehicles = load_json(VEHICLE_FILE)
        available = [v for v in vehicles if v["is_available"]]
        if not available:
            messagebox.showinfo("Info", "No vehicles available.")
            return
        options = [f"{v['vehicle_id']} - {v['make']} {v['model']}" for v in available]
        selected = simpledialog.askstring("Rent", f"Available:
" + "
".join(options) + "
Enter vehicle ID:")
        for v in vehicles:
            if v["vehicle_id"] == selected and v["is_available"]:
                v["is_available"] = False
                rentals = load_json(RENTAL_FILE)
                rental_id = f"R{len(rentals)+1:03}"
                rental = {
                    "rental_id": rental_id,
                    "customer_id": customer["user_id"],
                    "customer_name": customer["name"],
                    "vehicle": f"{v['make']} {v['model']}",
                    "vehicle_id": v["vehicle_id"]
                }
                rentals.append(rental)
                save_json(RENTAL_FILE, rentals)
                save_json(VEHICLE_FILE, vehicles)
                messagebox.showinfo("Success", f"Rented {v['make']} {v['model']}")
                return

    def return_vehicle():
        rentals = load_json(RENTAL_FILE)
        my_rentals = [r for r in rentals if r["customer_id"] == customer["user_id"]]
        if not my_rentals:
            messagebox.showinfo("Info", "No active rentals.")
            return
        selected = simpledialog.askstring("Return", "
".join([f"{r['rental_id']} - {r['vehicle']}" for r in my_rentals]) + "
Enter rental ID to return:")
        for r in my_rentals:
            if r["rental_id"] == selected:
                rentals.remove(r)
                save_json(RENTAL_FILE, rentals)
                vehicles = load_json(VEHICLE_FILE)
                for v in vehicles:
                    if v["vehicle_id"] == r["vehicle_id"]:
                        v["is_available"] = True
                        break
                save_json(VEHICLE_FILE, vehicles)
                history = load_json(RENTAL_HISTORY_FILE)
                r["days"] = 3  # static for now
                history.append(r)
                save_json(RENTAL_HISTORY_FILE, history)
                messagebox.showinfo("Returned", f"{r['vehicle']} returned.")
                return

    tk.Label(dash, text=f"Welcome, {customer['name']}", font=("Arial", 16)).pack(pady=10)
    tk.Button(dash, text="View Available Vehicles", command=view_available).pack(pady=2)
    tk.Button(dash, text="Rent Vehicle", command=rent_vehicle).pack(pady=2)
    tk.Button(dash, text="Return Vehicle", command=return_vehicle).pack(pady=2)
    tk.Button(dash, text="Logout", command=dash.destroy).pack(pady=5)

# ===== Dashboard Switcher =====
def open_dashboard(user):
    if user["role"] == "admin":
        admin_dashboard(user)
    else:
        customer_dashboard(user)

# ===== GUI START =====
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
