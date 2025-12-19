import tkinter as tk

class AnalyticsWindow(tk.Toplevel):
    def __init__(self, parent, analytics_class, db):
        super().__init__(parent)
        self.title("Analytics / Total Sales")
        self.geometry("600x400")  
        self.configure(bg="#E6E6FA")  
        self.analytics_class = analytics_class
        self.db = db

        self.main_frame = tk.Frame(self, bg="#E6E6FA")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Button(self.main_frame, text="Refresh", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", font=("Helvetica", 10, "bold"), command=self.refresh_data).pack(pady=5)

        self.canvas = tk.Canvas(self.main_frame, bg="#E6E6FA", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.main_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#E6E6FA")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        
        self.refresh_data()

    def refresh_data(self):
        
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        data = self.analytics_class.summary()
        total_sales = self.analytics_class.total_sales()
        avg_rating = self.analytics_class.average_rating()
        popular_items = self.analytics_class.popular_items()
        delivery_data = self.analytics_class.delivery_summary()
        payment_data = self.analytics_class.payment_summary()
        feedback_data = self.analytics_class.feedback_summary()

        summary_frame = tk.Frame(self.scrollable_frame, bg="#F3E5F5", bd=2, relief="ridge", padx=10, pady=10)
        summary_frame.pack(fill=tk.X, pady=10)
        tk.Label(summary_frame, text="Analytics Summary", font=("Helvetica", 16, "bold"), bg="#F3E5F5", fg="#8A2BE2").pack(anchor="w")
        msg = (f"Total Orders: {data[0]}\n"
               f"Successful Orders: {data[1]}\n"
               f"Pending Orders: {data[2]}\n"
               f"Canceled Orders: {data[3]}\n\n"
               f"Total Sales: ₱{total_sales:.2f}\n"
               f"Average Rating: {avg_rating:.1f}/5\n\n"
               f"Delivery Summary:\n"
               f"  Pending: {delivery_data[0]}\n"
               f"  In Transit: {delivery_data[1]}\n"
               f"  Delivered: {delivery_data[2]}\n\n"
               f"Payment Summary:\n"
               f"  Successful: {payment_data[0]}\n"
               f"  Pending: {payment_data[1]}\n\n"
               f"Feedback Summary:\n"
               f"  Total Feedback: {feedback_data[0]}\n"
               f"  Avg Rating: {feedback_data[1]:.1f}/5\n\n"
               f"Popular Items:\n" + "\n".join([f"{item[0]}: {item[1]} sold" for item in popular_items]))
        tk.Label(summary_frame, text=msg, font=("Helvetica", 11), bg="#F3E5F5", fg="#4B0082", justify=tk.LEFT, anchor="w").pack(anchor="w")

       


class AnalyticsWindow(tk.Toplevel):
    def __init__(self, parent, analytics_class, db):
        super().__init__(parent)
        self.title("Analytics / Total Sales")
        self.geometry("400x650")
        self.configure(bg="#E6E6FA")
        self.analytics_class = analytics_class
        self.db = db

        self.main_frame = tk.Frame(self, bg="#E6E6FA")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Button(
            self.main_frame,
            text="Refresh",
            bg="#D8BFD8",
            fg="#4B0082",
            activebackground="#8A2BE2",
            font=("Helvetica", 10, "bold"),
            command=self.refresh_data
        ).pack(pady=5)

        self.canvas = tk.Canvas(self.main_frame, bg="#E6E6FA", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.main_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#E6E6FA")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.refresh_data()

    def refresh_data(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        data = self.analytics_class.summary()
        total_sales = self.analytics_class.total_sales()
        avg_rating = self.analytics_class.average_rating()
        popular_items = self.analytics_class.popular_items()
        delivery_data = self.analytics_class.delivery_summary()
        payment_data = self.analytics_class.payment_summary()
        feedback_data = self.analytics_class.feedback_summary()

        summary_frame = tk.Frame(self.scrollable_frame, bg="#F3E5F5", bd=2, relief="ridge", padx=10, pady=10)
        summary_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            summary_frame,
            text="Analytics Summary",
            font=("Helvetica", 16, "bold"),
            bg="#F3E5F5",
            fg="#8A2BE2"
        ).pack(anchor="w")
        
        summary_text = (
            f"Total Orders: {data[0]}\n"
            f"Successful Orders: {data[1]}\n"
            f"Pending Orders: {data[2]}\n"
            f"Canceled Orders: {data[3]}\n\n"
            f"Total Sales: ₱{total_sales:.2f}\n"
            f"Average Rating: {avg_rating:.1f}/5\n\n"
            f"Delivery Summary:\n"
            f"  Pending: {delivery_data[0]}\n"
            f"  In Transit: {delivery_data[1]}\n"
            f"  Delivered: {delivery_data[2]}\n\n"
            f"Payment Summary:\n"
            f"  Successful: {payment_data[0]}\n"
            f"  Pending: {payment_data[1]}\n\n"
            f"Feedback Summary:\n"
            f"  Total Feedback: {feedback_data[0]}\n"
            f"  Avg Rating: {feedback_data[1]:.1f}/5\n\n"
            f"Popular Items:\n" + "\n".join([f"{item[0]}: {item[1]} sold" for item in popular_items])
        )
        
        tk.Label(
            summary_frame,
            text=summary_text,
            font=("Helvetica", 11),
            bg="#F3E5F5",
            fg="#4B0082",
            justify=tk.LEFT,
            anchor="w"
        ).pack(anchor="w")

