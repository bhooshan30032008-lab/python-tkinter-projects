# Python Tkinter Projects

A collection of three desktop GUI applications built with Python (`tkinter`) and MySQL.

## Projects Included
1. **Student Record Manager** (`Project_1/Student_Record_Manager.py`) – Full CRUD application to add, view, update, and delete student records in MySQL (`tkinter_db`).
2. **Library Book Management System** (`Project_2/college_portal.py`) – GUI application to add, update, and delete books in MySQL (`library_db`).
3. **Canteen Billing System** (`Project_3/canteen_billing_system.py`) – Desktop billing system for managing canteen orders and totals (`canteen_db`).

## Setup & How to Run
1. Install the MySQL connector:
   ```bash
   pip install mysql-connector-python
   ```
2. Update `DB_CONFIG` in each `.py` file with your local MySQL username and password.
3. Run any project:
   ```bash
   python Project_1/Student_Record_Manager.py
   ```