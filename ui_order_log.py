import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta

class OrderLogWindow(tk.Toplevel):
    """
    Management window for Admins.
    Tabs: Order History (Manage orders) and Inventory (Manage stock).
    """
    def __init__(self, parent, receipt_workflow, menu_class):
        super().__init__(parent)
        self.title("Management Window")
        self.geometry("1500x750")
        self.configure(bg="#E6E6FA")
        self.workflow = receipt_workflow
        self.menu_class = menu_class 
        self.receipt_data = []  

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill=tk.BOTH, expand=True)

        self.tab_orders = tk.Frame(self.tabs, bg="#E6E6FA")
        self.tabs.add(self.tab_orders, text="  Order History  ")
        self.setup_orders_tab()

        self.tab_inventory = tk.Frame(self.tabs, bg="#E6E6FA")
        self.tabs.add(self.tab_inventory, text="  Inventory & Details  ")
        self.setup_inventory_tab()

    def setup_orders_tab(self):
        """Sets up the Treeview for listing orders and the Action Buttons."""
        search_frame = tk.Frame(self.tab_orders, bg="#E6E6FA")
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(search_frame, text="Search Customer / Order ID:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=35, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 12))
        search_entry.pack(side=tk.LEFT, padx=10)
        self.search_var.trace_add("write", lambda *a: self.load_receipts())

        self.tree_canvas = tk.Canvas(self.tab_orders, bg="#E6E6FA", highlightthickness=0)
        self.tree_scrollbar_v = tk.Scrollbar(self.tab_orders, orient="vertical", command=self.tree_canvas.yview)
        self.tree_scrollbar_h = tk.Scrollbar(self.tab_orders, orient="horizontal", command=self.tree_canvas.xview)
        self.tree_frame = tk.Frame(self.tree_canvas, bg="#E6E6FA", width=1510, height=450)
        self.tree_frame.pack_propagate(False) 

        self.tree_frame.bind("<Configure>", lambda e: self.tree_canvas.configure(scrollregion=self.tree_canvas.bbox("all")))
        self.tree_canvas.create_window((755, 245), window=self.tree_frame, anchor="center")
        self.tree_canvas.configure(yscrollcommand=self.tree_scrollbar_v.set, xscrollcommand=self.tree_scrollbar_h.set)
        self.tree_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=12, pady=5)
        self.tree_scrollbar_v.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_scrollbar_h.pack(side=tk.BOTTOM, fill=tk.X)

        columns = ("ReceiptID", "Customer", "OrderID", "Total", "Status", "Schedule", "PaymentMethod", "PaymentStatus", "DeliveryStatus", "DeliveryAddress", "Rating")
        self.tree = ttk.Treeview(self.tree_frame, columns=columns, show="headings", height=20)
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "DeliveryAddress":
                self.tree.column(col, stretch=True, width=200, anchor="center") 
            else:
                self.tree.column(col, stretch=True, width=100, anchor="center")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        btn_frame = tk.Frame(self.tab_orders, bg="#E6E6FA", bd=2, relief="ridge")
        btn_frame.pack(pady=10, side=tk.BOTTOM, fill=tk.X) 
        def create_btn(text, cmd, color="#D8BFD8", text_color="#4B0082"):
            tk.Button(btn_frame, text=text, bg=color, fg=text_color, activebackground="#8A2BE2", width=16, font=("Helvetica", 10, "bold"), command=cmd).pack(side=tk.LEFT, padx=6, pady=5)
        create_btn("Refresh", self.load_receipts)
        create_btn("Update All Status", self.update_all_status)
        create_btn("Update Delivery", self.update_delivery_status)
        create_btn("Add Feedback", self.add_feedback)
        create_btn("View Details/Bill", self.view_order_items)
        create_btn("Delete Order", self.delete_order, color="#FF6961", text_color="#FFFFFF")
        self.load_receipts()

    def load_receipts(self):
        """Fetches receipts from database and populates Treeview."""
        for r in self.tree.get_children(): self.tree.delete(r)
        self.receipt_data = self.workflow.list_receipts(self.search_var.get().strip())
        if not self.receipt_data: return
        for r in self.receipt_data:
            self.tree.insert("", tk.END, values=(
                r["receipt_id"], r["customer"], r["order_id"], f"₱{r['amount']:.2f}",
                r["status"], r["schedule"], r["payment_method"], r["payment_status"],
                r["delivery_status"], r.get("delivery_address", "") or "", r["rating"]
            ))

    def setup_inventory_tab(self):
        """Sets up the Inventory Management tab."""
        inv_search_frame = tk.Frame(self.tab_inventory, bg="#E6E6FA")
        inv_search_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(inv_search_frame, text="Search Item:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(side=tk.LEFT)
        self.inv_search_var = tk.StringVar()
        inv_search_entry = tk.Entry(inv_search_frame, textvariable=self.inv_search_var, width=35, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 12))
        inv_search_entry.pack(side=tk.LEFT, padx=10)
        self.inv_search_var.trace_add("write", lambda *a: self.load_inventory())

        columns = ("ID", "Item Name", "Category", "Price", "Stock")
        self.inv_tree = ttk.Treeview(self.tab_inventory, columns=columns, show="headings", height=25)
        self.inv_tree.heading("ID", text="ID")
        self.inv_tree.heading("Item Name", text="Item Name")
        self.inv_tree.heading("Category", text="Category")
        self.inv_tree.heading("Price", text="Price")
        self.inv_tree.heading("Stock", text="Stock")

        self.inv_tree.column("ID", width=50, anchor="center")
        self.inv_tree.column("Item Name", width=250, anchor="center")
        self.inv_tree.column("Category", width=120, anchor="center")
        self.inv_tree.column("Price", width=80, anchor="center")
        self.inv_tree.column("Stock", width=80, anchor="center")

        self.inv_tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        btn_frame = tk.Frame(self.tab_inventory, bg="#E6E6FA")
        btn_frame.pack(fill=tk.X, pady=10)
        tk.Button(btn_frame, text="Edit Details / Stock", bg="#D8BFD8", fg="#4B0082", font=("Helvetica", 12, "bold"), command=self.edit_item_details_popup).pack(pady=5)
        tk.Button(btn_frame, text="Refresh List", bg="#D8BFD8", fg="#4B0082", font=("Helvetica", 12, "bold"), command=self.load_inventory).pack(pady=5)

        self.load_inventory()

    def load_inventory(self):
        for r in self.inv_tree.get_children(): self.inv_tree.delete(r)
        search = self.inv_search_var.get().strip()
        items = self.menu_class.get_all_items_with_stock(search)
        for item in items:
            self.inv_tree.insert("", "end", values=(item[0], item[1], item[2], item[3], item[4]), tags=(item[0],))

    def edit_item_details_popup(self):
        sel = self.inv_tree.selection()
        if not sel:
            messagebox.showwarning("Selection", "Please select an item to update.")
            return
        
        item_id = self.inv_tree.item(sel[0])["tags"][0]
        search = self.inv_search_var.get().strip()
        all_items = self.menu_class.get_all_items_with_stock(search)
        full_item = next((i for i in all_items if i[0] == item_id), None)
        if not full_item: return

        cat = full_item[2]

        popup = tk.Toplevel(self)
        popup.title(f"Edit Details: {full_item[1]}")
        popup.geometry("500x750")
        popup.configure(bg="#E6E6FA")

        main_frame = tk.Frame(popup, bg="#E6E6FA", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(main_frame, text=f"Editing: {full_item[1]}", bg="#E6E6FA", font=("Helvetica", 14, "bold")).pack(pady=(0, 10))

        tk.Label(main_frame, text="Stock Quantity:", bg="#E6E6FA", font=("Helvetica", 10, "bold")).pack(anchor="w")
        stock_var = tk.IntVar(value=full_item[4])
        tk.Spinbox(main_frame, from_=0, to=9999, textvariable=stock_var, width=10).pack(anchor="w", pady=2)

        tk.Label(main_frame, text="Description:", bg="#E6E6FA", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10,0))
        desc_text = tk.Text(main_frame, height=3, width=50)
        desc_text.insert("1.0", full_item[5] or "")
        desc_text.pack(anchor="w")

        # Dynamic fields based on category
        ingr_text = None
        serv_entry = None
        prep_entry = None
        mat_entry = None
        dim_entry = None
        cap_entry = None

        if cat == "Furniture": 
            tk.Label(main_frame, text="Material:", bg="#E6E6FA").pack(anchor="w", pady=(10,0))
            mat_entry = tk.Entry(main_frame, width=40)
            mat_entry.insert(0, full_item[9] or "")
            mat_entry.pack(anchor="w")

            tk.Label(main_frame, text="Dimensions / Size:", bg="#E6E6FA").pack(anchor="w", pady=(5,0))
            dim_entry = tk.Entry(main_frame, width=40)
            dim_entry.insert(0, full_item[10] or "")
            dim_entry.pack(anchor="w")

            tk.Label(main_frame, text="Capacity:", bg="#E6E6FA").pack(anchor="w", pady=(5,0))
            cap_entry = tk.Entry(main_frame, width=40)
            cap_entry.insert(0, full_item[11] or "")
            cap_entry.pack(anchor="w")
        else:
            tk.Label(main_frame, text="Ingredients (Allergies):", bg="#E6E6FA", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10,0))
            ingr_text = tk.Text(main_frame, height=3, width=50)
            ingr_text.insert("1.0", full_item[6] or "")
            ingr_text.pack(anchor="w")

            tk.Label(main_frame, text="Serving Size:", bg="#E6E6FA").pack(anchor="w", pady=(5,0))
            serv_entry = tk.Entry(main_frame, width=40)
            serv_entry.insert(0, full_item[7] or "")
            serv_entry.pack(anchor="w")

            tk.Label(main_frame, text="Preparation Method:", bg="#E6E6FA").pack(anchor="w", pady=(5,0))
            prep_entry = tk.Entry(main_frame, width=40)
            prep_entry.insert(0, full_item[8] or "")
            prep_entry.pack(anchor="w")

        def save():
            try:
                stock = stock_var.get()
                if stock < 0:
                    messagebox.showerror("Invalid Input", "Stock quantity cannot be negative.")
                    return
            except Exception:
                messagebox.showerror("Invalid Input", "Please enter a valid number for stock.")
                return

            desc = desc_text.get("1.0", tk.END).strip()
            
            i_val, s_val, p_val = "", "", ""
            m_val, d_val, c_val = "", "", ""

            if cat == "Furniture":
                m_val = mat_entry.get().strip()
                d_val = dim_entry.get().strip()
                c_val = cap_entry.get().strip()
            else:
                i_val = ingr_text.get("1.0", tk.END).strip()
                s_val = serv_entry.get().strip()
                p_val = prep_entry.get().strip()

            self.menu_class.update_item_details(item_id, desc, i_val, s_val, p_val, m_val, d_val, c_val, stock)
            self.load_inventory()
            popup.destroy()
            messagebox.showinfo("Success", "Details updated.")

        tk.Button(main_frame, text="Save Changes", bg="#D8BFD8", font=("Helvetica", 12, "bold"), command=save).pack(pady=20)

    def update_all_status(self):
        sel = self.tree.selection()
        if not sel: return
        tree_values = self.tree.item(sel[0])["values"]
        receipt_id, order_id = tree_values[0], tree_values[2]
        delivery = self.workflow.delivery_details(order_id)
        popup = tk.Toplevel(self)
        popup.title("Update All Status")
        popup.geometry("450x450")
        popup.configure(bg="#E6E6FA")
        tk.Label(popup, text="Order Status:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=4)
        order_status_var = tk.StringVar(value=tree_values[4])

        ttk.Combobox(popup, textvariable=order_status_var, values=["pending", "successful", "canceled"], state="readonly", font=("Helvetica", 12)).pack(pady=4)
        tk.Label(popup, text="Payment Status:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=4)
        pay_stat = tree_values[7] if tree_values[7] != "N/A" else "pending"
        payment_status_var = tk.StringVar(value=pay_stat)

        ttk.Combobox(popup, textvariable=payment_status_var, values=["pending", "completed", "failed"], state="readonly", font=("Helvetica", 12)).pack(pady=4)
        tk.Label(popup, text="Schedule Date:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=4)
        
        dates = [(date.today() + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(730)]
        schedule_var = tk.StringVar(value=tree_values[5])

        ttk.Combobox(popup, textvariable=schedule_var, values=dates, state="readonly", font=("Helvetica", 12)).pack(pady=4)
        tk.Label(popup, text="Delivery Status:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=4)
        delivery_status_var = tk.StringVar(value=delivery[2] if delivery else "pending")
        
        # --- ADDED "Picked Up" and "N/A" options here ---
        ttk.Combobox(popup, textvariable=delivery_status_var, values=["pending", "in transit", "delivered", "canceled", "failed", "Picked Up", "N/A"], state="readonly", font=("Helvetica", 12)).pack(pady=4)
        
        delivery_address_var = tk.StringVar()
        tk.Label(popup, text="Delivery Address:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=4)
        tk.Entry(popup, textvariable=delivery_address_var, width=40, bg="#F3E5F5").pack(pady=4)
        if delivery and len(delivery) > 5: delivery_address_var.set(delivery[5] or "")
        
        def confirm_update():
            try:
                self.workflow.update_status(
                    receipt_id=receipt_id, order_id=order_id, schedule_date=schedule_var.get(),
                    order_status=order_status_var.get(), payment_status=payment_status_var.get(),
                    delivery_status=delivery_status_var.get(), delivery_address=delivery_address_var.get().strip() or None,
                )
                self.load_receipts()
                popup.destroy()
                messagebox.showinfo("Success", "Order status updated.")
            except ValueError as e:
                messagebox.showerror("Scheduling Error", str(e))

        tk.Button(popup, text="Confirm All Updates", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", font=("Helvetica", 12, "bold"), command=confirm_update).pack(pady=12)

    def update_delivery_status(self):
        sel = self.tree.selection()
        if not sel: return
        tree_values = self.tree.item(sel[0])["values"]
        receipt_id, order_id = tree_values[0], tree_values[2]
        delivery = self.workflow.delivery_details(order_id)
        if not delivery:
            messagebox.showerror("Error", "No delivery record.")
            return
        popup = tk.Toplevel(self)
        popup.title("Update Delivery")
        popup.geometry("400x300")
        popup.configure(bg="#E6E6FA")

        tk.Label(popup, text="Delivery Status:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=8)
        delivery_status_var = tk.StringVar(value=delivery[2] if delivery else "pending")
        
        # --- ADDED "Picked Up" and "N/A" options here ---
        ttk.Combobox(popup, textvariable=delivery_status_var, values=["pending", "in transit", "delivered", "canceled", "failed", "Picked Up", "N/A"], state="readonly", font=("Helvetica", 12)).pack(pady=8)
        
        tk.Label(popup, text="Delivery Address:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12, "bold")).pack(pady=8)
        delivery_address_var = tk.StringVar(value=delivery[5] or "" if delivery and len(delivery) > 5 else "")
        tk.Entry(popup, textvariable=delivery_address_var, width=40, bg="#F3E5F5").pack(pady=8)
        def confirm():
            self.workflow.update_status(
                receipt_id=receipt_id, order_id=order_id, schedule_date=tree_values[5],
                order_status=tree_values[4], payment_status=tree_values[7],
                delivery_status=delivery_status_var.get(), delivery_address=delivery_address_var.get().strip() or None
            )
            self.load_receipts()
            popup.destroy()
        tk.Button(popup, text="Update", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", command=confirm).pack(pady=12)

    def add_feedback(self):
        sel = self.tree.selection()
        if not sel: return
        tree_values = self.tree.item(sel[0])["values"]
        popup = tk.Toplevel(self)
        popup.title("Add Feedback")
        popup.geometry("300x150") 
        popup.configure(bg="#E6E6FA")
        
        tk.Label(popup, text="Rating (1-5):", bg="#E6E6FA", fg="#4B0082").pack(pady=8)
        rating_var = tk.IntVar()
        tk.Spinbox(popup, from_=1, to=5, textvariable=rating_var, bg="#F3E5F5").pack(pady=8)
        
        def confirm():
            self.workflow.add_feedback(tree_values[2], rating_var.get(), "")
            self.load_receipts()
            popup.destroy()
            
        tk.Button(popup, text="Add", bg="#D8BFD8", command=confirm).pack(pady=12)

    def delete_order(self):
        sel = self.tree.selection()
        if not sel: return
        tree_values = self.tree.item(sel[0])["values"]
        if messagebox.askyesno("Confirm", "Delete order?"):
            self.workflow.delete_order(tree_values[2], tree_values[0])
            self.load_receipts()

    def view_order_items(self):
        """Displays a text-based bill/receipt with breakdown."""
        sel = self.tree.selection()
        if not sel: return
        tree_values = self.tree.item(sel[0])["values"]
        receipt_id, order_id = tree_values[0], tree_values[2]
        
        # We need to store the calculated Grand Total to pass it to the Update Payment window
        self.current_calculated_grand_total = 0.0
        
        def refresh_details():
            self.load_receipts() 
            full_data = next((item for item in self.receipt_data if str(item["receipt_id"]) == str(receipt_id)), None)
            items = self.workflow.order_items(order_id)
            render_text(full_data, items)
            
        popup = tk.Toplevel(self)
        popup.title(f"Order {order_id} Billing & Items")
        popup.geometry("600x650")   
        popup.configure(bg="#E6E6FA")
        text_area = tk.Text(popup, wrap="word", font=("Helvetica", 12), bg="#F3E5F5", fg="#4B0082", height=20)
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        def render_text(full_data, items):
            text_area.config(state="normal")
            text_area.delete("1.0", tk.END)
            details = ""
            if full_data:
                details += f"CUSTOMER: {full_data['customer']}\n"
                details += f"THEME:    {full_data.get('theme', 'N/A')}\n"
                details += f"VENUE:    {full_data.get('venue', 'N/A')}\n"
                details += f"NOTES:    {full_data.get('notes', 'N/A')}\n"
                
                # Show Delivery Status prominently
                d_stat = full_data.get('delivery_status', 'Pending')
                details += f"DELIVERY: {d_stat}\n"
                details += "-" * 50 + "\n"
            
            details += "ITEMS ORDERED:\n"
            subtotal = 0.0
            if items:
                for it in items:
                     name, price, qty = it[0], it[1], it[2]
                     opts = it[3] if len(it) > 3 else ""
                     row_total = price * qty
                     subtotal += row_total
                     line_item = f"- {name}"
                     if opts: line_item += f" [{opts}]"
                     line_item += f" (x{qty}) | ₱{price:.2f} = ₱{row_total:.2f}\n"
                     details += line_item
            else: details += "No items found.\n"
            details += "-" * 50 + "\n"
            details += f"SUBTOTAL:         ₱{subtotal:,.2f}\n"
            
            if full_data:
                svc = float(full_data.get('service_charge', 0) or 0)
                
                # --- LOGIC FIX: Check if picked up ---
                d_stat = str(full_data.get('delivery_status', '')).lower()
                raw_delf = float(full_data.get('delivery_fee', 0) or 0)
                
                # If Status is Picked Up or N/A, set fee to 0 for calculation
                if d_stat in ['picked up', 'n/a', 'none', 'canceled']:
                    delf = 0.0
                else:
                    delf = raw_delf

                # Recalculate Grand Total manually to ensure accuracy
                # (We ignore DB 'amount' column because it might still have the old fee added)
                gt = subtotal + svc + delf
                self.current_calculated_grand_total = gt

                dep = float(full_data.get('deposit', 0) or 0)

                details += f"SERVICE CHARGE:   ₱{svc:,.2f}\n"
                
                if delf == 0 and raw_delf > 0:
                    details += f"DELIVERY FEE:     ₱0.00 (Waived/Picked Up)\n"
                else:
                    details += f"DELIVERY FEE:     ₱{delf:,.2f}\n"
                    
                details += f"GRAND TOTAL:      ₱{gt:,.2f}\n"
                details += "-" * 30 + "\n"
                details += f"AMOUNT PAID:      ₱{dep:,.2f}\n"
                
                if dep >= gt:
                    change = dep - gt
                    details += f"CHANGE:           ₱{change:,.2f}\n"
                    details += f"REMAINING BAL:    ₱0.00\n"
                else:
                    bal = gt - dep
                    details += f"REMAINING BAL:    ₱{bal:,.2f}\n"

            text_area.insert("1.0", details)
            text_area.config(state="disabled")
            
        refresh_details()
        
        def open_update_balance():
            """
            Opens a dialog to update the amount paid.
            Uses the dynamically calculated Grand Total (excluding delivery if picked up).
            """
            full_data = next((item for item in self.receipt_data if str(item["receipt_id"]) == str(receipt_id)), None)
            if not full_data: return
            
            curr_dep = float(full_data.get('deposit', 0) or 0)
            
            # Use the calculated total (which respected the Pick Up logic)
            grand_total = self.current_calculated_grand_total

            w = tk.Toplevel(popup)
            w.title("Update Payment")
            w.geometry("300x280") 
            w.configure(bg="#E6E6FA")
            
            tk.Label(w, text="Paid Deposit / Payment:", bg="#E6E6FA", fg="#4B0082").pack(pady=5)
            
            d_var_str = tk.StringVar(value=str(curr_dep))
            tk.Entry(w, textvariable=d_var_str, bg="#F3E5F5").pack(pady=5)
            
            tk.Label(w, text="Remaining Balance:", bg="#E6E6FA", fg="#4B0082").pack(pady=5)
            b_var = tk.DoubleVar()
            tk.Entry(w, textvariable=b_var, bg="#E6E6FA", state="readonly").pack(pady=5)

            tk.Label(w, text="Change (If Overpaid):", bg="#E6E6FA", fg="#4B0082").pack(pady=5)
            change_var = tk.DoubleVar(value=0.0)
            tk.Entry(w, textvariable=change_var, bg="#E6E6FA", state="readonly", fg="red").pack(pady=5)
            
            def auto_compute(*args):
                try:
                    val = d_var_str.get()
                    if not val: 
                        deposit_val = 0.0
                    else:
                        deposit_val = float(val)
                    
                    difference = grand_total - deposit_val
                    
                    if difference > 0:
                        b_var.set(difference)
                        change_var.set(0.0)
                    else:
                        b_var.set(0.0)
                        change_var.set(abs(difference)) 
                        
                except ValueError:
                    pass
            
            auto_compute()
            d_var_str.trace_add("write", auto_compute)

            def save_financials():
                try:
                    r_id = int(receipt_id)
                    final_dep = float(d_var_str.get() or 0)
                    final_bal = b_var.get()
                    
                    self.workflow.update_financials(r_id, final_dep, final_bal)
                    w.destroy()
                    refresh_details() 
                    messagebox.showinfo("Success", "Payment details updated.")
                except ValueError:
                    messagebox.showerror("Error", "Invalid deposit amount or ID.")
                except Exception as e:
                    messagebox.showerror("Database Error", f"Could not save: {e}")
            
            tk.Button(w, text="Save Changes", bg="#D8BFD8", command=save_financials).pack(pady=10)
            
        tk.Button(popup, text="Update Balance / Payment", bg="#D8BFD8", fg="#4B0082", font=("Helvetica", 12, "bold"), command=open_update_balance).pack(pady=10)