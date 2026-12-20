import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector # type: ignore

# --- MYSQL CONNECTION CONFIG (Offline Local Server) ---
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",  # Replace with your MySQL root password
    "database": "library_db"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# --- DATABASE CRUD OPERATIONS ---
def add_book():
    bid = entry_id.get().strip()
    title = entry_title.get().strip()
    author = entry_author.get().strip()
    status = combo_status.get().strip()

    if not (bid and title and author and status):
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    try:
        conn = get_connection()
        cur = conn.cursor()
        sql = "INSERT INTO books (book_id, title, author, status) VALUES (%s, %s, %s, %s)"
        cur.execute(sql, (int(bid), title, author, status))
        conn.commit()
        cur.close()
        conn.close()
        messagebox.showinfo("Success", "Book added to library_db!")
        clear_fields()
        fetch_books()
    except mysql.connector.IntegrityError:
        messagebox.showerror("Duplicate Error", f"Book ID {bid} already exists!")
    except ValueError:
        messagebox.showerror("Format Error", "Book ID must be an integer!")
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def fetch_books():
    for row in tree.get_children():
        tree.delete(row)
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM books ORDER BY book_id")
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)
        cur.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def update_book():
    bid = entry_id.get().strip()
    title = entry_title.get().strip()
    author = entry_author.get().strip()
    status = combo_status.get().strip()

    if not bid:
        messagebox.showwarning("Selection Error", "Enter or select a Book ID to update!")
        return

    try:
        conn = get_connection()
        cur = conn.cursor()
        sql = "UPDATE books SET title=%s, author=%s, status=%s WHERE book_id=%s"
        cur.execute(sql, (title, author, status, int(bid)))
        conn.commit()
        affected = cur.rowcount
        cur.close()
        conn.close()

        if affected == 0:
            messagebox.showwarning("Not Found", f"No book found with ID {bid}.")
        else:
            messagebox.showinfo("Success", "Book details updated!")
            clear_fields()
            fetch_books()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def delete_book():
    bid = entry_id.get().strip()
    if not bid:
        messagebox.showwarning("Selection Error", "Enter or select a Book ID to delete!")
        return

    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM books WHERE book_id=%s", (int(bid),))
        conn.commit()
        affected = cur.rowcount
        cur.close()
        conn.close()

        if affected == 0:
            messagebox.showwarning("Not Found", f"No book found with ID {bid}.")
        else:
            messagebox.showinfo("Deleted", "Book removed from library_db!")
            clear_fields()
            fetch_books()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def select_row(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    if values:
        clear_fields()
        entry_id.insert(0, values[0])
        entry_title.insert(0, values[1])
        entry_author.insert(0, values[2])
        combo_status.set(values[3])

def clear_fields():
    entry_id.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    combo_status.set("Available")

# --- GUI LAYOUT ---
root = tk.Tk()
root.title("Library Book Management System - Tkinter + MySQL")
root.geometry("680x460")
root.resizable(False, False)

tk.Label(root, text="Library Book Management System", font=("Segoe UI", 16, "bold")).pack(pady=10)

form_frame = tk.Frame(root)
form_frame.pack(pady=5)

tk.Label(form_frame, text="Book ID:", font=("Segoe UI", 10)).grid(row=0, column=0, padx=8, pady=6, sticky="e")
entry_id = tk.Entry(form_frame, width=22, font=("Segoe UI", 10))
entry_id.grid(row=0, column=1, padx=8, pady=6)

tk.Label(form_frame, text="Book Title:", font=("Segoe UI", 10)).grid(row=0, column=2, padx=8, pady=6, sticky="e")
entry_title = tk.Entry(form_frame, width=24, font=("Segoe UI", 10))
entry_title.grid(row=0, column=3, padx=8, pady=6)

tk.Label(form_frame, text="Author:", font=("Segoe UI", 10)).grid(row=1, column=0, padx=8, pady=6, sticky="e")
entry_author = tk.Entry(form_frame, width=22, font=("Segoe UI", 10))
entry_author.grid(row=1, column=1, padx=8, pady=6)

tk.Label(form_frame, text="Status:", font=("Segoe UI", 10)).grid(row=1, column=2, padx=8, pady=6, sticky="e")
combo_status = ttk.Combobox(form_frame, values=["Available", "Issued"], state="readonly", width=21, font=("Segoe UI", 10))
combo_status.set("Available")
combo_status.grid(row=1, column=3, padx=8, pady=6)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Book", width=13, bg="#2e7d32", fg="white", font=("Segoe UI", 10, "bold"), command=add_book).grid(row=0, column=0, padx=6)
tk.Button(btn_frame, text="Update Book", width=13, bg="#1565c0", fg="white", font=("Segoe UI", 10, "bold"), command=update_book).grid(row=0, column=1, padx=6)
tk.Button(btn_frame, text="Delete Book", width=13, bg="#c62828", fg="white", font=("Segoe UI", 10, "bold"), command=delete_book).grid(row=0, column=2, padx=6)
tk.Button(btn_frame, text="Clear", width=10, font=("Segoe UI", 10), command=clear_fields).grid(row=0, column=3, padx=6)

cols = ("Book ID", "Title", "Author", "Status")
tree = ttk.Treeview(root, columns=cols, show="headings", height=10)
for col in cols:
    tree.heading(col, text=col)
tree.column("Book ID", width=90, anchor="center")
tree.column("Title", width=250)
tree.column("Author", width=190)
tree.column("Status", width=110, anchor="center")
tree.pack(pady=10, padx=20, fill="x")
tree.bind("<<TreeviewSelect>>", select_row)

fetch_books()
root.mainloop()