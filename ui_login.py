import tkinter as tk
from tkinter import messagebox
from backend.data import Database
from function import Admin, Customer, Menu, Orders, OrderDetails, Receipts, Analytics, Delivery, Feedback, Staff 
from ui_main import CateringMainWindow

class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Catering System - Login")
        self.geometry("450x400")
        self.configure(bg="#E6E6FA")

        self.db = Database()
        self.admin_class = Admin(self.db)
        self.customer_class = Customer(self.db)
        self.menu_class = Menu(self.db)
        self.orders_class = Orders(self.db)
        self.order_details_class = OrderDetails(self.db)
        self.receipts_class = Receipts(self.db)
        self.analytics_class = Analytics(self.db)
        self.delivery_class = Delivery(self.db)
        self.feedback_class = Feedback(self.db)
        self.staff_class = Staff(self.db)  

        tk.Label(self, text="Catering Services System", font=("Helvetica", 24, "bold"), bg="#E6E6FA", fg="#8A2BE2").pack(pady=24)
        tk.Label(self, text="Username:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 14)).pack(pady=8)
        self.username_entry = tk.Entry(self, font=("Helvetica", 14), bg="#F3E5F5", fg="#4B0082")
        self.username_entry.pack(pady=8)
        tk.Label(self, text="Password:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 14)).pack(pady=8)
        self.password_entry = tk.Entry(self, show="*", font=("Helvetica", 14), bg="#F3E5F5", fg="#4B0082")
        self.password_entry.pack(pady=8)

        tk.Button(
            self,
            text="Login",
            bg="#D8BFD8",
            fg="#4B0082",
            activebackground="#8A2BE2",
            width=22,
            height=2,
            font=("Helvetica", 14, "bold"),
            command=self.login
        ).pack(pady=12)

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        self.admin_class._username = username
        self.admin_class._password = password
        if self.admin_class.authenticate():
            self.withdraw()
            main = CateringMainWindow(
                self.db,
                self.admin_class,
                self.customer_class,
                self.menu_class,
                self.orders_class,
                self.order_details_class,
                self.receipts_class,
                self.analytics_class,
                self.delivery_class,
                self.feedback_class,
                self.staff_class 
            )
            main.protocol("WM_DELETE_WINDOW", lambda: self.destroy())
        else:
            messagebox.showerror("Error", "Invalid Credentials")