import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector as mysql


conn = mysql.connect(host="localhost", user="root", password="root")
cursor = conn.cursor()

try:
    cursor.execute('CREATE DATABASE donation')
    cursor.execute("USE donation")
except:
    cursor.execute("USE donation")

# Tables
cursor.execute("CREATE TABLE IF NOT EXISTS admins (username VARCHAR(50) PRIMARY KEY, password VARCHAR(50))")
cursor.execute("CREATE TABLE IF NOT EXISTS donors (id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(100),contact VARCHAR(20),item VARCHAR(100),quantity INT)")
cursor.execute("CREATE TABLE IF NOT EXISTS inventory (item VARCHAR(100) PRIMARY KEY, quantity INT)")
cursor.execute("CREATE TABLE IF NOT EXISTS acceptors (id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(100),contact VARCHAR(20),item VARCHAR(100),quantity INT,status VARCHAR(20) DEFAULT 'Pending')")

# Default admin
try:
    cursor.execute("INSERT INTO admins VALUES ('ADMIN','123');")
except:
    pass

# ADMIN FUNCTIONS
def admin_branch():
    admin = tk.Toplevel(root)
    admin.title("Admin Login")
    admin.geometry("400x220")
    admin.configure(bg="#FFF8F0")

    tk.Label(admin, text="Username", bg="#FFF8F0", font=("Calibri", 12)).grid(row=0, column=0, padx=10, pady=10)
    tk.Label(admin, text="Password", bg="#FFF8F0", font=("Calibri", 12)).grid(row=1, column=0, padx=10, pady=10)

    username = tk.Entry(admin, font=("Calibri", 12))
    password = tk.Entry(admin, show="*", font=("Calibri", 12))
    username.grid(row=0, column=1, padx=10, pady=10)
    password.grid(row=1, column=1, padx=10, pady=10)

    def check_admin():
        u, p = username.get(), password.get()
        cursor.execute("SELECT * FROM admins WHERE username=%s AND password=%s", (u, p))
        if cursor.fetchone():
            messagebox.showinfo("Success", "Admin login successful!")
            admin.destroy()
            open_admin_dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials!")

    tk.Button(admin, text="Login", command=check_admin, bg="#8CC0A0", fg="white", font=("Segoe UI", 10,'bold')).grid(
        row=2, column=0, columnspan=2, pady=20)

def open_admin_dashboard():
    dash = tk.Toplevel(root)
    header_frame = tk.Frame(root, bg="#FFF8F0", padx=20, pady=20)
    header_frame.pack(fill=tk.X, pady=(20, 10), padx=30)
    dash.title("Admin Dashboard")
    dash.geometry("800x700")
    dash.configure(bg="#FFF8F0")
    
    dash.logo = tk.PhotoImage(file="C:/Users/jvnbo/OneDrive/Desktop/Ammu/icons for proj/small.png")
    
    header_frame = tk.Frame(dash, bg="#FFF8F0", padx=20, pady=20)
    header_frame.pack(fill=tk.X, pady=(20, 10), padx=30)
    
    tk.Label(header_frame,image=dash.logo, bg="#FFF8F0").pack(side="left")
    tk.Label(header_frame, text="Admin Dashboard", font=("Segoe UI", 16, "bold"), bg="#FFF8F0", fg="#333").pack()




    tk.Button(dash, text="View Donors", command=view_donors, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="View Inventory", command=view_inventory, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="View Acceptors", command=view_acceptors, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="Process Requests", command=process_requests, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="Approved Requests", command=approved, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="Pending Requests", command=pending, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="Rejected Requests", command=rejected, bg="#8CC0A0", fg="white", width=20, font=("Calibri", 12)).pack(pady=5)
    tk.Button(dash, text="Logout", width=20,bg="#e94545", fg="white", font=("Calibri",12),command=dash.destroy).pack(pady=30)

def approved():
    top = tk.Toplevel(root)
    top.title("Approved Requests")
    top.geometry("700x400")
    top.configure(bg="#FFF8F0")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))

    cols = ("ID", "Name", "Contact", "Item", "Quantity", "Status")
    tree = ttk.Treeview(top, columns=cols, show='headings')
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.pack(fill=tk.BOTH, expand=True, pady=10)

    tree.delete(*tree.get_children())
    cursor.execute("SELECT * FROM acceptors where status='Approved'")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def pending():
    top = tk.Toplevel(root)
    top.title("Pending Requests")
    top.geometry("700x400")
    top.configure(bg="#FFF8F0")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))

    cols = ("ID", "Name", "Contact", "Item", "Quantity", "Status")
    tree = ttk.Treeview(top, columns=cols, show='headings')
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.pack(fill=tk.BOTH, expand=True, pady=10)

    tree.delete(*tree.get_children())
    cursor.execute("SELECT * FROM acceptors where status='Pending'")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def rejected():
    top = tk.Toplevel(root)
    top.title("Rejected Requests")
    top.geometry("700x400")
    top.configure(bg="#FFF8F0")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))



    cols = ("ID", "Name", "Contact", "Item", "Quantity", "Status")
    tree = ttk.Treeview(top, columns=cols, show='headings')
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.pack(fill=tk.BOTH, expand=True, pady=10)

    tree.delete(*tree.get_children())
    cursor.execute("SELECT * FROM acceptors where status='Rejected'")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)
    
    
def process_requests():
    top = tk.Toplevel(root)
    top.title("Process Requests")
    top.geometry("700x400")
    top.configure(bg="#FFF8F0")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))

    cols = ("ID", "Name", "Contact", "Item", "Quantity", "Status")
    tree = ttk.Treeview(top, columns=cols, show='headings')
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_requests():
        tree.delete(*tree.get_children())
        cursor.execute("SELECT * FROM acceptors")
        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    def approve_request():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a request first!")
            return
        values = tree.item(selected[0], "values")
        req_id = int(values[0])
        item = values[3].lower()
        qty = int(values[4])

        cursor.execute("SELECT quantity FROM inventory WHERE item=%s", (item,))
        inv = cursor.fetchone()

        if inv and inv[0] >= qty:
            new_qty = inv[0] - qty
            cursor.execute("UPDATE inventory SET quantity=%s WHERE item=%s", (new_qty, item))
            cursor.execute("UPDATE acceptors SET status='Approved' WHERE id=%s", (req_id,))
            conn.commit()
            messagebox.showinfo("Success", f"Request {req_id} approved!")
            load_requests()
        else:
            messagebox.showerror("Error", "Not enough items in inventory!")

    def reject_request():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a request first!")
            return
        req_id = int(tree.item(selected[0], "values")[0])
        cursor.execute("UPDATE acceptors SET status='Rejected' WHERE id=%s", (req_id,))
        conn.commit()
        messagebox.showinfo("Rejected", f"Request {req_id} has been rejected.")
        load_requests()

    tk.Button(top, text="Approve", command=approve_request, bg="#8CC0A0", fg="white", width=15).pack(side=tk.LEFT, padx=20, pady=10)
    tk.Button(top, text="Reject", command=reject_request, bg="#e94545", fg="white", width=15).pack(side=tk.LEFT, padx=20, pady=10)

    load_requests()

# VIEW 
def view_donors():
    top = tk.Toplevel(root)
    top.title("All Donors")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))
    
    tree = ttk.Treeview(top, columns=("ID","Name","Contact","Item","Quantity"), show='headings')
    for col in ("ID","Name","Contact","Item","Quantity"):
        tree.heading(col, text=col)
    tree.pack(fill=tk.BOTH, expand=True)
    cursor.execute("SELECT * FROM donors")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def view_inventory():
    top = tk.Toplevel(root)
    top.title("Inventory")
    tree = ttk.Treeview(top, columns=("Item","Quantity"), show='headings')
    tree.heading("Item", text="Item")
    tree.heading("Quantity", text="Quantity")
    tree.pack(fill=tk.BOTH, expand=True)
    cursor.execute("SELECT * FROM inventory")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def view_acceptors():
    top = tk.Toplevel(root)
    top.title("All Acceptors")

    style = ttk.Style()
    style.theme_use("default")  

    style.configure("Treeview",
                background="#FAF9F6",
                foreground="#333",
                fieldbackground="#FAF9F6",
                rowheight=28,
                font=("Calibri", 11))

    style.configure("Treeview.Heading",
                background="#8CC0A0",
                foreground="white",
                font=("Calibri", 12, "bold"))
    
    tree = ttk.Treeview(top, columns=("ID","Name","Contact","Item","Quantity","Status"), show='headings')
    for col in ("ID","Name","Contact","Item","Quantity","Status"):
        tree.heading(col, text=col)
    tree.pack(fill=tk.BOTH, expand=True)
    cursor.execute("SELECT * FROM acceptors")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

#USER FUNCTIONS 
def user_branch():
    user = tk.Toplevel(root)
    user.title("User Dashboard")
    user.geometry("500x400")
    user.configure(bg="#FFF8F0")
    user.logo = tk.PhotoImage(file="C:/Users/jvnbo/OneDrive/Desktop/Ammu/icons for proj/small.png")
    
    header_frame = tk.Frame(user, bg="#FFF8F0", padx=20, pady=20)
    header_frame.pack(fill=tk.X, pady=(20, 10), padx=30)
    
    tk.Label(header_frame,image=user.logo, bg="#FFF8F0").pack(side="left")
    tk.Label(header_frame, text="Welcome User!", font=("Segoe UI", 16, "bold"), bg="#FFF8F0", fg="#333").pack()

    tk.Button(user, text="Donate Item", command=donor_form, bg="#8CC0A0", fg="white", width=20, font=("Calibri",12)).pack(pady=5)
    tk.Button(user, text="Request Item", command=accept_form, bg="#8CC0A0", fg="white", width=20, font=("Calibri",12)).pack(pady=5)
    tk.Button(user, text="Check My Requests", command=checkstatus, bg="#8CC0A0", fg="white", width=20, font=("Calibri",12)).pack(pady=5)

def accept_form():
    form = tk.Toplevel(root)
    form.title("Receiver Form")
    form.geometry("500x400")
    form.configure(bg="#FFF8F0")

    tk.Label(form, text="Your Name", bg="#FFF8F0").grid(row=0, column=0, padx=10, pady=10)
    tk.Label(form, text="Contact", bg="#FFF8F0").grid(row=1, column=0, padx=10, pady=10)
    tk.Label(form, text="Item Required", bg="#FFF8F0").grid(row=2, column=0, padx=10, pady=10)
    tk.Label(form, text="Quantity", bg="#FFF8F0").grid(row=3, column=0, padx=10, pady=10)


    name = tk.Entry(form)
    contact = tk.Entry(form)
    qty = tk.Entry(form)

    name.grid(row=0, column=1, padx=10, pady=10)
    contact.grid(row=1, column=1, padx=10, pady=10)
    qty.grid(row=3, column=1, padx=10, pady=10)

    
    frame = tk.Frame(form)
    frame.grid(row=2, column=1, padx=10, pady=10)

    scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
    item_listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, height=2, width=20)
    scrollbar.config(command=item_listbox.yview)

    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    item_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

    
    cursor.execute("SELECT * FROM inventory")  
    items = cursor.fetchall()  

    for itm in items:
        item_listbox.insert(tk.END, itm[0])

    def save_req():
        try:
            selected_index = item_listbox.curselection()
            if not selected_index:
                messagebox.showwarning("Warning", "Please select an item!")
                return
            selected_item = item_listbox.get(selected_index[0])
            n, c, q = name.get(), contact.get(), int(qty.get())
            cursor.execute("INSERT INTO acceptors(name, contact, item, quantity) VALUES (%s, %s, %s, %s)", (n, c, selected_item.lower(), q))
            conn.commit()
            messagebox.showinfo("Success", "Request submitted successfully!")
            name.delete(0, tk.END)
            contact.delete(0, tk.END)
            qty.delete(0, tk.END)
            item_listbox.selection_clear(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid quantity.")

    tk.Button(form, text="Submit Request", command=save_req, bg="#8CC0A0", fg="white").grid(row=4, column=0, columnspan=2, pady=20)


def donor_form():
    form = tk.Toplevel(root)
    form.title("Donor Form")
    form.geometry("500x400")
    form.configure(bg="#FFF8F0")

    tk.Label(form, text="Your Name", bg="#FFF8F0").grid(row=0, column=0, padx=10, pady=10)
    tk.Label(form, text="Contact", bg="#FFF8F0").grid(row=1, column=0, padx=10, pady=10)
    tk.Label(form, text="Item Donated", bg="#FFF8F0").grid(row=2, column=0, padx=10, pady=10)
    tk.Label(form, text="Quantity", bg="#FFF8F0").grid(row=3, column=0, padx=10, pady=10)

    name = tk.Entry(form); contact = tk.Entry(form); item = tk.Entry(form); qty = tk.Entry(form)
    name.grid(row=0, column=1, padx=10, pady=10)
    contact.grid(row=1, column=1, padx=10, pady=10)
    item.grid(row=2, column=1, padx=10, pady=10)
    qty.grid(row=3, column=1, padx=10, pady=10)

    def save_donor():
        n,c,q = name.get(), contact.get(), int(qty.get())
        i= item.get().lower()
        no=len(i)-1
        f=i[0:no]+'%'
        cursor.execute("INSERT INTO donors(name,contact,item,quantity) VALUES (%s,%s,%s,%s)", (n,c,i,q))
        cursor.execute("SELECT quantity FROM inventory WHERE item like %s",(f,))
        row = cursor.fetchone()
        if row:
            cursor.execute("UPDATE inventory SET quantity=%s WHERE item like %s", (row[0]+q,f))
        else:
            cursor.execute("INSERT INTO inventory(item,quantity) VALUES (%s,%s)", (i,q))
        conn.commit()
        messagebox.showinfo("Success","Donation recorded successfully!")
        name.delete(0,tk.END); contact.delete(0,tk.END); item.delete(0,tk.END); qty.delete(0,tk.END)

    tk.Button(form, text="Submit Donation", command=save_donor, bg="#8CC0A0", fg="white").grid(row=4, column=0, columnspan=2, pady=20)

# USER REQUEST 
def checkstatus():
    top = tk.Toplevel(root)
    top.title("My Request Status")
    top.configure(bg="#FFF8F0")

    tk.Label(top, text="Enter Your Name to View Requests:", bg="#FFF8F0").pack(pady=10)
    user_name_entry = tk.Entry(top, font=("Calibri",12))
    user_name_entry.pack(pady=5)

    cols = ("ID","Name","Contact","Item","Quantity","Status")
    tree = ttk.Treeview(top, columns=cols, show='headings')
    for col in cols: tree.heading(col, text=col)
    tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_status():
        tree.delete(*tree.get_children())
        user_name = user_name_entry.get()
        cursor.execute("SELECT * FROM acceptors WHERE name=%s", (user_name,))
        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    tk.Button(top, text="Check Requests", command=load_status, bg="#8CC0A0", fg="white").pack(pady=10)


#Root Window
root = tk.Tk()
root.title("Donation App")
root.geometry('600x700')
root.configure(bg="#f5f5f5")


logo = tk.PhotoImage(file="C:/Users/jvnbo/OneDrive/Desktop/Ammu/icons for proj/hearts.png")

root.option_add("*Font", "Calibri 12")
root.option_add("*Label.Font", "Calibri 12")
header_frame = tk.Frame(root, bg="#FFF8F0", padx=20, pady=20)
header_frame.pack(fill=tk.X, pady=(20, 10), padx=30)

tk.Label(header_frame,image=logo, bg="#FFF8F0").pack(pady=(0,10))
tk.Label(header_frame, text="Open Hearts Foundation", font=("Segoe UI", 20, "bold"), bg="#FFF8F0", fg="#333").pack()
tk.Label(header_frame, text="Helping hands, one donation at a time", font=("Segoe UI", 12), bg="#FFF8F0", fg="#666").pack()


btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=40)

tk.Button(root, text="Admin", width=20, command=admin_branch, bg="#8CC0A0", fg="white", font=("Calibri",13,'bold')).pack(pady=15)
tk.Button(root, text="User", width=20, command=user_branch, bg="#8CC0A0", fg="white", font=("Calibri",13,'bold')).pack(pady=15)

root.mainloop()