import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD@",  # Replace with your MySQL root password
    "database": "tkinter_db"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# --- DATABASE CRUD OPERATIONS ---
def add_student():
    roll = entry_roll.get().strip()
    name = entry_name.get().strip()
    dept = entry_dept.get().strip()
    cgpa = entry_cgpa.get().strip()

    if not (roll and name and dept and cgpa):
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    try:
        conn = get_connection()
        cur = conn.cursor()
        sql = "INSERT INTO student (roll_no, name, department, cgpa) VALUES (%s, %s, %s, %s)"
        cur.execute(sql, (int(roll), name, dept, float(cgpa)))
        conn.commit()
        cur.close()
        conn.close()

        messagebox.showinfo("Success", "Student record added to MySQL!")
        clear_fields()
        fetch_students()
    except mysql.connector.IntegrityError:
        messagebox.showerror("Duplicate Error", f"Roll No {roll} already exists!")
    except ValueError:
        messagebox.showerror("Format Error", "Roll No must be an integer and CGPA a number.")
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))

def fetch_students():
    for row in tree.get_children():
        tree.delete(row)
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM student ORDER BY roll_no")
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)
        cur.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))

def update_student():
    roll = entry_roll.get().strip()
    name = entry_name.get().strip()
    dept = entry_dept.get().strip()
    cgpa = entry_cgpa.get().strip()

    if not roll:
        messagebox.showwarning("Selection Error", "Select a row or enter Roll No to update.")
        return

    try:
        conn = get_connection()
        cur = conn.cursor()
        sql = "UPDATE student SET name=%s, department=%s, cgpa=%s WHERE roll_no=%s"
        cur.execute(sql, (name, dept, float(cgpa), int(roll)))
        conn.commit()
        updated = cur.rowcount
        cur.close()
        conn.close()

        if updated:
            messagebox.showinfo("Updated", "MySQL record updated!")
            clear_fields()
            fetch_students()
        else:
            messagebox.showerror("Not Found", f"No student found with Roll No {roll}.")
    except ValueError:
        messagebox.showerror("Format Error", "Invalid Roll No or CGPA.")

def delete_student():
    roll = entry_roll.get().strip()
    if not roll:
        messagebox.showwarning("Selection Error", "Select a record or enter Roll No.")
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM student WHERE roll_no=%s", (int(roll),))
    conn.commit()
    deleted = cur.rowcount
    cur.close()
    conn.close()

    if deleted:
        messagebox.showinfo("Deleted", f"Roll No {roll} deleted from MySQL.")
        clear_fields()
        fetch_students()
    else:
        messagebox.showerror("Not Found", f"No student found with Roll No {roll}.")

def on_row_select(event):
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        clear_fields()
        entry_roll.insert(0, values[0])
        entry_name.insert(0, values[1])
        entry_dept.insert(0, values[2])
        entry_cgpa.insert(0, values[3])

def clear_fields():
    entry_roll.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_dept.delete(0, tk.END)
    entry_cgpa.delete(0, tk.END)

# --- TKINTER GUI ---
root = tk.Tk()
root.title("APP Project - Tkinter + Local MySQL")
root.geometry("620x460")
root.resizable(False, False)

tk.Label(root, text="Student Record Management System", font=("Arial", 15, "bold"), pady=10).pack()

form_frame = tk.Frame(root, padx=20, pady=5)
form_frame.pack(fill="x")

tk.Label(form_frame, text="Roll No:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
entry_roll = tk.Entry(form_frame, width=22)
entry_roll.grid(row=0, column=1, padx=10)

tk.Label(form_frame, text="Name:", font=("Arial", 10)).grid(row=0, column=2, sticky="w", pady=5)
entry_name = tk.Entry(form_frame, width=22)
entry_name.grid(row=0, column=3, padx=10)

tk.Label(form_frame, text="Department:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
entry_dept = tk.Entry(form_frame, width=22)
entry_dept.grid(row=1, column=1, padx=10)

tk.Label(form_frame, text="CGPA:", font=("Arial", 10)).grid(row=1, column=2, sticky="w", pady=5)
entry_cgpa = tk.Entry(form_frame, width=22)
entry_cgpa.grid(row=1, column=3, padx=10)

btn_frame = tk.Frame(root, pady=12)
btn_frame.pack()

tk.Button(btn_frame, text="Add Record", width=13, bg="#2e7d32", fg="white", command=add_student).grid(row=0, column=0, padx=6)
tk.Button(btn_frame, text="Update Record", width=13, bg="#1565c0", fg="white", command=update_student).grid(row=0, column=1, padx=6)
tk.Button(btn_frame, text="Delete Record", width=13, bg="#c62828", fg="white", command=delete_student).grid(row=0, column=2, padx=6)
tk.Button(btn_frame, text="Clear", width=10, command=clear_fields).grid(row=0, column=3, padx=6)

table_frame = tk.Frame(root, padx=20, pady=5)
table_frame.pack(fill="both", expand=True)

columns = ("Roll No", "Name", "Department", "CGPA")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=135, anchor="center")

tree.bind("<<TreeviewSelect>>", on_row_select)
tree.pack(fill="both", expand=True)

fetch_students()
root.mainloop()