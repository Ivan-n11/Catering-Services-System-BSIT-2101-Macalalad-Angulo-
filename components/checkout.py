import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class CheckoutWindow(tk.Toplevel):
    def __init__(self, parent, dates, cart_total, on_confirm):
        super().__init__(parent)
        self.title("Finalize Order & Billing")
        self.geometry("500x750") 
        self.configure(bg="#E6E6FA")
        self.on_confirm = on_confirm
        self.cart_total = cart_total

        # Scroll
        main_frame = tk.Frame(self, bg="#E6E6FA")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Display Subtotal
        tk.Label(
            main_frame,
            text=f"Subtotal (Items): ₱{self.cart_total:,.2f}",
            bg="#E6E6FA",
            fg="#4B0082",
            font=("Helvetica", 14, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        # Schedule
        tk.Label(main_frame, text="Select Schedule Date:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11, "bold")).pack(anchor="w")
        self.date_var = tk.StringVar()
        date_cb = ttk.Combobox(main_frame, textvariable=self.date_var, values=dates, state="readonly", font=("Helvetica", 11))
        date_cb.pack(fill=tk.X, pady=5)
        if dates: date_cb.current(0)

        # Event Theme
        tk.Label(main_frame, text="Event Theme:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=(5,0))
        self.theme_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.theme_var, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 11)).pack(fill=tk.X, pady=5)

        # Venue 
        tk.Label(main_frame, text="Venue:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=(5,0))
        self.venue_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.venue_var, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 11)).pack(fill=tk.X, pady=5)

        # Notes 
        tk.Label(main_frame, text="Notes:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=(5,0))
        self.notes_text = tk.Text(main_frame, height=3, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 11))
        self.notes_text.pack(fill=tk.X, pady=5)

        # Additional Costs
        costs_frame = tk.LabelFrame(main_frame, text="Additional Costs", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold"))
        costs_frame.pack(fill=tk.X, pady=10)

        # Service Charge
        tk.Label(costs_frame, text="Service Charge (%):", bg="#E6E6FA", fg="#4B0082").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.service_charge_var = tk.StringVar(value="0")
        tk.Entry(costs_frame, textvariable=self.service_charge_var, width=10, bg="#F3E5F5").grid(row=0, column=1, padx=5, pady=5)

        # Delivery Fee
        tk.Label(costs_frame, text="Delivery Fee (₱):", bg="#E6E6FA", fg="#4B0082").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.delivery_fee_var = tk.StringVar(value="0")
        tk.Entry(costs_frame, textvariable=self.delivery_fee_var, width=10, bg="#F3E5F5").grid(row=1, column=1, padx=5, pady=5)

        # Downpayment
        tk.Label(costs_frame, text="Downpayment (₱):", bg="#E6E6FA", fg="#4B0082").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.deposit_var = tk.StringVar(value="0")
        tk.Entry(costs_frame, textvariable=self.deposit_var, width=10, bg="#F3E5F5").grid(row=2, column=1, padx=5, pady=5)

        # Live Total Display
        self.total_display_var = tk.StringVar(value=f"Total: ₱{self.cart_total:,.2f}")
        tk.Label(costs_frame, textvariable=self.total_display_var, bg="#E6E6FA", fg="#8A2BE2", font=("Helvetica", 12, "bold")).grid(row=3, column=0, columnspan=2, pady=10)

        # Bind updates
        self.service_charge_var.trace_add("write", self.update_total)
        self.delivery_fee_var.trace_add("write", self.update_total)

        # Payment & Type 
        self.payment_var = tk.StringVar()
        payment_cb = ttk.Combobox(main_frame, textvariable=self.payment_var, values=["cash", "card", "online"], state="readonly", font=("Helvetica", 11))
        payment_cb.pack(fill=tk.X, pady=5)
        payment_cb.current(0)

        self.order_type_var = tk.StringVar(value="Pickup")
        order_type_cb = ttk.Combobox(main_frame, textvariable=self.order_type_var, values=["Pickup", "Delivery"], state="readonly", font=("Helvetica", 11))
        order_type_cb.pack(fill=tk.X, pady=5)

        self.delivery_address_var = tk.StringVar()
        self.address_entry = tk.Entry(main_frame, textvariable=self.delivery_address_var, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 11))
        
        def toggle_address(*_):
            if self.order_type_var.get() == "Delivery":
                self.address_entry.pack(fill=tk.X, pady=5)
            else:
                self.address_entry.pack_forget()
        self.order_type_var.trace_add("write", toggle_address)

        #  Confirm 
        tk.Button(main_frame, text="Confirm Order", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", font=("Helvetica", 14, "bold"), command=self._confirm).pack(pady=20, fill=tk.X)

    def update_total(self, *args):
        try:
            svc_pct = float(self.service_charge_var.get() or 0)
            del_fee = float(self.delivery_fee_var.get() or 0)
            
            svc_amt = self.cart_total * (svc_pct / 100)
            grand_total = self.cart_total + svc_amt + del_fee
            
            self.total_display_var.set(f"Total: ₱{grand_total:,.2f}")
        except ValueError:
            pass

    def _confirm(self):
        try:
            svc_pct = float(self.service_charge_var.get() or 0)
            del_fee = float(self.delivery_fee_var.get() or 0)
            deposit = float(self.deposit_var.get() or 0)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for fees and deposit.")
            return

        schedule = self.date_var.get()
        payment = self.payment_var.get()
        otype = self.order_type_var.get()
        address = self.delivery_address_var.get().strip()
        theme = self.theme_var.get().strip()
        venue = self.venue_var.get().strip()
        notes = self.notes_text.get("1.0", tk.END).strip()

        if otype == "Delivery" and not address:
            messagebox.showwarning("Missing Address", "Enter delivery address.")
            return

        self.on_confirm(schedule, payment, otype, address, theme, venue, notes, svc_pct, del_fee, deposit)
        self.destroy()