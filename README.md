# 💚 Open Hearts Foundation

> *Helping hands, one donation at a time.*

**Open Hearts Foundation** is a desktop donation management app built with Python, Tkinter and MySQL. It connects people who want to donate items with people who need them, while giving an admin full control over inventory and request approvals.

---

## ✨ Features

### 👤 User Portal
- **Donate Item**: submit a donation with name, contact, item and quantity. The inventory updates automatically.
- **Request Item**: pick an available item from the live inventory list and submit a request.
- **Check My Requests**: look up the status of your requests (Pending / Approved / Rejected) by name.

### 🛠️ Admin Portal
- Secure login with username and password.
- **View Donors**: see every donation made.
- **View Inventory**: see current stock levels.
- **View Acceptors**: see every request received.
- **Process Requests**: approve or reject requests. Approving a request automatically deducts the quantity from inventory, and the system blocks approval if stock is insufficient.
- Filtered views for **Approved**, **Pending** and **Rejected** requests.

---

## 🧰 Tech Stack

| Component | Technology |
|-----------|------------|
| Language  | Python 3 |
| GUI       | Tkinter / ttk |
| Database  | MySQL |
| Connector | `mysql-connector-python` |

---

## 🗄️ Database Schema

The app creates a database named `donation` and the following tables automatically on first run:

| Table | Columns |
|-------|---------|
| `admins` | `username` (PK), `password` |
| `donors` | `id` (PK, auto), `name`, `contact`, `item`, `quantity` |
| `inventory` | `item` (PK), `quantity` |
| `acceptors` | `id` (PK, auto), `name`, `contact`, `item`, `quantity`, `status` (default `Pending`) |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- MySQL Server running locally
- Tkinter (bundled with most Python installs)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/open-hearts-foundation.git
   cd open-hearts-foundation
   ```

2. **Install the dependency**
   ```bash
   pip install mysql-connector-python
   ```

3. **Configure the database connection**

   In `OPEN_HEARTS_FOUNDATION.py`, update the credentials to match your MySQL setup:
   ```python
   conn = mysql.connect(host="localhost", user="root", password="root")
   ```

4. **Update the image paths**

   The app loads logo images from local paths. Change these lines to point to your own image files (or place them in an `assets/` folder and use relative paths):
   ```python
   tk.PhotoImage(file="path/to/small.png")   # used in the admin and user dashboards
   tk.PhotoImage(file="path/to/hearts.png")  # used on the home screen
   ```

5. **Run the app**
   ```bash
   python OPEN_HEARTS_FOUNDATION.py
   ```

### Default Admin Login

| Username | Password |
|----------|----------|
| `ADMIN`  | `123`    |

> ⚠️ This is for development only. Change the default credentials before any real-world use.

---

## 📖 How It Works

1. A **donor** submits an item through the User portal, and the item is added to the inventory.
2. A **receiver** browses the inventory and submits a request for an item.
3. The **admin** reviews pending requests and approves or rejects each one.
4. On approval, stock is deducted from inventory. The receiver can check the outcome under *Check My Requests*.

---

## 🔮 Future Improvements

- Hash passwords (e.g. with `bcrypt`) instead of storing them in plain text
- Move database credentials into environment variables or a config file
- Add admin account management (add / remove admins)
- Add user accounts so requests are tied to a login rather than a name
- Add search, filters and export (CSV) for reports
- Use relative paths for assets and package the app as an executable

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome. Feel free to fork the repo and open a pull request.

## 📄 License

This project is open source. Add a license of your choice (e.g. MIT) in a `LICENSE` file.
