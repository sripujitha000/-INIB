
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime


class BankingSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Online Banking System")
        self.root.geometry("600x500")
        self.root.config(bg="#EAF2F8")
        self.root.resizable(False, False)

        # Store demo accounts during the application session
        self.users = {}

        self.current_user = None

        self.login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # LOGIN SCREEN
    def login_screen(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="ONLINE BANKING SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#EAF2F8",
            fg="#154360"
        ).pack(pady=25)

        tk.Label(self.root, text="Username",
                 bg="#EAF2F8").pack()

        self.username = tk.Entry(self.root, width=30)
        self.username.pack(pady=5)

        tk.Label(self.root, text="Password",
                 bg="#EAF2F8").pack()

        self.password = tk.Entry(
            self.root, width=30, show="*"
        )
        self.password.pack(pady=5)

        tk.Button(
            self.root,
            text="Login",
            command=self.login,
            bg="#2874A6",
            fg="white",
            width=22
        ).pack(pady=12)

        tk.Button(
            self.root,
            text="Create New Account",
            command=self.register,
            bg="#27AE60",
            fg="white",
            width=22
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="New users can register here",
            bg="#EAF2F8",
            fg="gray"
        ).pack(pady=10)

    # ACCOUNT REGISTRATION
    def register(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="CREATE NEW ACCOUNT",
            font=("Arial", 20, "bold"),
            bg="#EAF2F8",
            fg="#154360"
        ).pack(pady=25)

        tk.Label(
            self.root, text="Choose Username",
            bg="#EAF2F8"
        ).pack()

        username_entry = tk.Entry(self.root, width=30)
        username_entry.pack(pady=7)

        tk.Label(
            self.root, text="Choose Password",
            bg="#EAF2F8"
        ).pack()

        password_entry = tk.Entry(
            self.root, width=30, show="*"
        )
        password_entry.pack(pady=7)

        def create_account():
            username = username_entry.get().strip()
            password = password_entry.get().strip()

            if not username or not password:
                messagebox.showerror(
                    "Error", "All fields are required!"
                )
                return

            if username in self.users:
                messagebox.showerror(
                    "Error", "Username already exists!"
                )
                return

            self.users[username] = {
                "password": password,
                "balance": 0.0,
                "history": []
            }

            messagebox.showinfo(
                "Success",
                "Account created successfully! Please login."
            )

            self.login_screen()

        tk.Button(
            self.root,
            text="Register",
            command=create_account,
            bg="#27AE60",
            fg="white",
            width=20
        ).pack(pady=15)

        tk.Button(
            self.root,
            text="Back to Login",
            command=self.login_screen,
            width=20
        ).pack()

    # USER LOGIN
    def login(self):
        username = self.username.get().strip()
        password = self.password.get()

        if not username or not password:
            messagebox.showerror(
                "Error", "Please enter username and password."
            )
            return

        if username in self.users:
            if self.users[username]["password"] == password:
                self.current_user = username
                self.dashboard()
            else:
                messagebox.showerror(
                    "Error", "Incorrect password!"
                )
        else:
            messagebox.showerror(
                "Error", "Account not found. Please register."
            )

    # MAIN DASHBOARD
    def dashboard(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text=f"Welcome, {self.current_user}!",
            font=("Arial", 21, "bold"),
            bg="#EAF2F8",
            fg="#154360"
        ).pack(pady=25)

        balance = self.users[self.current_user]["balance"]

        self.balance_label = tk.Label(
            self.root,
            text=f"Account Balance: Rs. {balance:.2f}",
            font=("Arial", 18, "bold"),
            bg="#EAF2F8",
            fg="green"
        )
        self.balance_label.pack(pady=15)

        tk.Button(
            self.root,
            text="Check Balance",
            command=self.check_balance,
            width=25,
            bg="#2874A6",
            fg="white"
        ).pack(pady=6)

        tk.Button(
            self.root,
            text="Deposit Money",
            command=self.deposit,
            width=25,
            bg="#27AE60",
            fg="white"
        ).pack(pady=6)

        tk.Button(
            self.root,
            text="Withdraw Money",
            command=self.withdraw,
            width=25,
            bg="#E67E22",
            fg="white"
        ).pack(pady=6)

        tk.Button(
            self.root,
            text="Transaction History",
            command=self.history,
            width=25,
            bg="#2874A6",
            fg="white"
        ).pack(pady=6)

        tk.Button(
            self.root,
            text="Logout",
            command=self.logout,
            width=25,
            bg="#C0392B",
            fg="white"
        ).pack(pady=15)

    # CHECK BALANCE
    def check_balance(self):
        balance = self.users[self.current_user]["balance"]

        messagebox.showinfo(
            "Account Balance",
            f"Your current balance is Rs. {balance:.2f}"
        )

    # DEPOSIT MONEY
    def deposit(self):
        amount = simpledialog.askstring(
            "Deposit Money",
            "Enter deposit amount:"
        )

        if amount is None:
            return

        try:
            amount = float(amount)

            if amount <= 0:
                messagebox.showerror(
                    "Error", "Enter a positive amount!"
                )
                return

        except ValueError:
            messagebox.showerror(
                "Error", "Please enter a valid number!"
            )
            return

        account = self.users[self.current_user]
        account["balance"] += amount

        self.record_transaction("Deposit", amount)
        self.update_balance()

        messagebox.showinfo(
            "Success",
            f"Rs. {amount:.2f} deposited successfully!"
        )

    # WITHDRAW MONEY
    def withdraw(self):
        amount = simpledialog.askstring(
            "Withdraw Money",
            "Enter withdrawal amount:"
        )

        if amount is None:
            return

        try:
            amount = float(amount)

            if amount <= 0:
                messagebox.showerror(
                    "Error", "Enter a positive amount!"
                )
                return

        except ValueError:
            messagebox.showerror(
                "Error", "Please enter a valid number!"
            )
            return

        account = self.users[self.current_user]

        if amount > account["balance"]:
            messagebox.showerror(
                "Error", "Insufficient funds!"
            )
            return

        account["balance"] -= amount

        self.record_transaction("Withdrawal", amount)
        self.update_balance()

        messagebox.showinfo(
            "Success",
            f"Rs. {amount:.2f} withdrawn successfully!"
        )

    # RECORD TRANSACTIONS
    def record_transaction(self, transaction_type, amount):
        account = self.users[self.current_user]

        account["history"].append({
            "type": transaction_type,
            "amount": amount,
            "date": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )
        })

    # UPDATE BALANCE
    def update_balance(self):
        balance = self.users[self.current_user]["balance"]

        self.balance_label.config(
            text=f"Account Balance: Rs. {balance:.2f}"
        )

    # TRANSACTION HISTORY
    def history(self):
        account = self.users[self.current_user]

        history_window = tk.Toplevel(self.root)
        history_window.title("Transaction History")
        history_window.geometry("500x350")

        tk.Label(
            history_window,
            text="Transaction History",
            font=("Arial", 17, "bold")
        ).pack(pady=12)

        text_area = tk.Text(
            history_window,
            height=14,
            width=58
        )
        text_area.pack(padx=10, pady=10)

        if not account["history"]:
            text_area.insert(
                tk.END, "No transactions available."
            )
        else:
            for transaction in account["history"]:
                text_area.insert(
                    tk.END,
                    f"Date: {transaction['date']}\n"
                    f"Type: {transaction['type']}\n"
                    f"Amount: Rs. {transaction['amount']:.2f}\n"
                    "-----------------------------\n"
                )

        text_area.config(state="disabled")

    # LOGOUT
    def logout(self):
        self.current_user = None
        self.login_screen()


if __name__ == "__main__":
    root = tk.Tk()
    app = BankingSystem(root)
    root.mainloop()
