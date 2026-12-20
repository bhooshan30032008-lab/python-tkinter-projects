import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector # type: ignore

# ---------------- DATABASE CONNECTION ----------------

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",  # Replace with your MySQL root password
    database="canteen_db"
)

cur = con.cursor()

# ---------------- FOOD PRICES ----------------

prices = {
    "Burger": 80,
    "Pizza": 120,
    "Sandwich": 60,
    "Fried Rice": 100,
    "Juice": 40
}

# ---------------- FUNCTIONS ----------------

def place_order():

    student = name_entry.get()
    food = food_box.get()
    quantity = quantity_entry.get()

    if student == "" or food == "" or quantity == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    try:
        quantity = int(quantity)

        if quantity <= 0:
            messagebox.showwarning("Warning", "Enter valid quantity")
            return

        total = prices[food] * quantity

        sql = """
        INSERT INTO orders
        (student, food, quantity, total)
        VALUES (%s, %s, %s, %s)
        """

        values = (student, food, quantity, total)

        cur.execute(sql, values)
        con.commit()

        messagebox.showinfo(
            "Success",
            "Order placed successfully!\nTotal = ₹" + str(total)
        )

        clear_fields()
        view_orders()

    except ValueError:
        messagebox.showerror("Error", "Quantity must be a number")


def view_orders():

    for item in table.get_children():
        table.delete(item)

    cur.execute("SELECT * FROM orders")

    for row in cur.fetchall():
        table.insert("", tk.END, values=row)


def search_order():

    keyword = search_entry.get()

    for item in table.get_children():
        table.delete(item)

    sql = """
    SELECT * FROM orders
    WHERE student LIKE %s OR food LIKE %s
    """

    value = "%" + keyword + "%"

    cur.execute(sql, (value, value))

    for row in cur.fetchall():
        table.insert("", tk.END, values=row)


def delete_order():

    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an order"
        )
        return

    order_id = table.item(selected[0])["values"][0]

    cur.execute(
        "DELETE FROM orders WHERE id = %s",
        (order_id,)
    )

    con.commit()

    messagebox.showinfo(
        "Success",
        "Order deleted successfully"
    )

    view_orders()


def clear_fields():

    name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)

    food_box.set("")

    price_label.config(
        text="Price: ₹0"
    )


def update_price(event=None):

    food = food_box.get()

    if food in prices:
        price_label.config(
            text="Price: ₹" + str(prices[food])
        )


# ---------------- GUI ----------------

root = tk.Tk()

root.title("College Canteen Pre-Order System")
root.geometry("900x650")
root.configure(bg="#F2F6FA")


# HEADER

header = tk.Frame(
    root,
    bg="#163A5F",
    height=80
)

header.pack(fill="x")


title = tk.Label(
    header,
    text="COLLEGE CANTEEN",
    font=("Arial", 24, "bold"),
    bg="#163A5F",
    fg="white"
)

title.pack(pady=(12, 0))


subtitle = tk.Label(
    header,
    text="Pre-Order System",
    font=("Arial", 12),
    bg="#163A5F",
    fg="white"
)

subtitle.pack()


# FORM

form = tk.Frame(
    root,
    bg="white",
    padx=20,
    pady=15
)

form.pack(
    pady=15,
    padx=30,
    fill="x"
)


# STUDENT NAME

tk.Label(
    form,
    text="Student Name",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(
    row=0,
    column=0,
    padx=10,
    pady=8
)

name_entry = tk.Entry(
    form,
    width=30
)

name_entry.grid(
    row=0,
    column=1,
    padx=10
)


# FOOD

tk.Label(
    form,
    text="Food Item",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(
    row=1,
    column=0,
    padx=10,
    pady=8
)

food_box = ttk.Combobox(
    form,
    values=list(prices.keys()),
    state="readonly",
    width=28
)

food_box.grid(
    row=1,
    column=1,
    padx=10
)

food_box.bind(
    "<<ComboboxSelected>>",
    update_price
)


# QUANTITY

tk.Label(
    form,
    text="Quantity",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(
    row=2,
    column=0,
    padx=10,
    pady=8
)

quantity_entry = tk.Entry(
    form,
    width=30
)

quantity_entry.grid(
    row=2,
    column=1,
    padx=10
)


# PRICE

price_label = tk.Label(
    form,
    text="Price: ₹0",
    font=("Arial", 13, "bold"),
    bg="white"
)

price_label.grid(
    row=3,
    column=1,
    pady=8
)


# BUTTONS

buttons = tk.Frame(
    root,
    bg="#F2F6FA"
)

buttons.pack(pady=5)


tk.Button(
    buttons,
    text="Place Order",
    command=place_order,
    width=16,
    bg="#27AE60",
    fg="white"
).grid(row=0, column=0, padx=6)


tk.Button(
    buttons,
    text="View Orders",
    command=view_orders,
    width=16,
    bg="#2980B9",
    fg="white"
).grid(row=0, column=1, padx=6)


tk.Button(
    buttons,
    text="Delete Order",
    command=delete_order,
    width=16,
    bg="#E74C3C",
    fg="white"
).grid(row=0, column=2, padx=6)


tk.Button(
    buttons,
    text="Clear",
    command=clear_fields,
    width=16,
    bg="#7F8C8D",
    fg="white"
).grid(row=0, column=3, padx=6)


# SEARCH

search_frame = tk.Frame(
    root,
    bg="#F2F6FA"
)

search_frame.pack(pady=10)


tk.Label(
    search_frame,
    text="Search Order:"
).pack(side=tk.LEFT)


search_entry = tk.Entry(
    search_frame,
    width=28
)

search_entry.pack(
    side=tk.LEFT,
    padx=8
)


tk.Button(
    search_frame,
    text="Search",
    command=search_order,
    bg="#8E44AD",
    fg="white"
).pack(side=tk.LEFT)


# TABLE

columns = (
    "ID",
    "Student",
    "Food",
    "Quantity",
    "Total"
)

table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=10
)

for column in columns:

    table.heading(
        column,
        text=column
    )

    table.column(
        column,
        width=150,
        anchor="center"
    )

table.pack(
    padx=30,
    pady=10,
    fill="both",
    expand=True
)


# START APPLICATION

view_orders()

root.mainloop()