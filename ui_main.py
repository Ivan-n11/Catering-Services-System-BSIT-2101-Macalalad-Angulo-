import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox, simpledialog, filedialog
import shutil
import os

from components.category_view import create_category_grid, get_image_path
from components.order_summary import OrderSummary
from components.checkout import CheckoutWindow
from ui_order_log import OrderLogWindow
from ui_analytics import AnalyticsWindow
from ui_staff import StaffWindow  
from function import OrderCart, OrderWorkflow, ReceiptWorkflow

class CateringMainWindow(tk.Toplevel):
    """
    The main dashboard for the system.
    Contains the Menu Grid, Order Cart, and navigation buttons.
    """
    def __init__(
        self,
        db,
        admin_class,
        customer_class,
        menu_class,
        orders_class,
        order_details_class,
        receipts_class,
        analytics_class,
        delivery_class,
        feedback_class,
        staff_class
    ):
        super().__init__()
        self.title("Catering System")
        self.geometry("1250x820")
        self.configure(bg="#E6E6FA")

        # Dependency Injection: Store all backend classes
        self.db = db
        self.admin_class = admin_class
        self.customer_class = customer_class
        self.menu_class = menu_class
        self.orders_class = orders_class
        self.order_details_class = order_details_class
        self.receipts_class = receipts_class
        self.analytics_class = analytics_class
        self.delivery_class = delivery_class
        self.feedback_class = feedback_class
        self.staff_class = staff_class

        # Styling
        style = ttk.Style()
        try: style.theme_use("clam") 
        except: pass
            
        style.configure("Treeview", background="#F3E5F5", foreground="#4B0082", fieldbackground="#F3E5F5", font=("Helvetica", 11))
        style.configure("Treeview.Heading", background="#C0A3E6", foreground="#4B0082", font=("Helvetica", 12, "bold"))
        style.map("Treeview", background=[("selected", "#D8BFD8")])

        # Initialize Logic Controllers
        self.order_cart = OrderCart()
        self.order_workflow = OrderWorkflow(
            self.db, self.customer_class, self.orders_class, 
            self.order_details_class, self.delivery_class, self.menu_class 
        )
        self.receipt_workflow = ReceiptWorkflow(
            self.db, self.receipts_class, self.orders_class, 
            self.delivery_class, self.feedback_class,
        )

        self.active_window = None
        self.selected_category = None
        self.category_buttons = {}

        self.create_main_ui()

    def create_main_ui(self):
        """Builds the main visual layout."""
        # Top Panel: Categories and Admin Buttons
        self.category_frame = tk.Frame(self, bg="#B19CD9", height=70)
        self.category_frame.pack(side=tk.TOP, fill=tk.X)
        
        self.categories = ["Appetizers", "Main Courses", "Side Dishes", "Desserts", "Drinks", "Equipments"]
        for category in self.categories:
            button = tk.Button(self.category_frame, text=category, bg="#C0A3E6", fg="#4B0082", width=16, height=2, font=("Helvetica", 11, "bold"), activebackground="#8A2BE2", command=lambda c=category: self.select_category(c))
            button.pack(side=tk.LEFT, padx=5, pady=12)
            self.category_buttons[category] = button

        tk.Button(self.category_frame, text="Add Menu Item", bg="#D8BFD8", fg="#4B0082", width=16, height=2, font=("Helvetica", 11, "bold"), activebackground="#8A2BE2", command=self.open_add_menu_window).pack(side=tk.RIGHT, padx=5, pady=12)
        tk.Button(self.category_frame, text="Create Admin", bg="#D8BFD8", fg="#4B0082", width=16, height=2, font=("Helvetica", 11, "bold"), activebackground="#8A2BE2", command=self.create_admin_ui).pack(side=tk.RIGHT, padx=5, pady=12)
        tk.Frame(self, bg="#8A2BE2", height=4).pack(side=tk.TOP, fill=tk.X, pady=(0, 12))

        # Center Panel: Menu Grid
        self.menu_frame = tk.Frame(self, bg="#F3E5F5")
        self.menu_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=12)

        # Right Panel: Order Summary (Cart)
        self.right_panel = tk.Frame(self, bg="#E6E6FA", width=380)
        self.right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=8, pady=8)

        tk.Button(self.right_panel, text="Accounts / Logout", bg="#D8BFD8", fg="#4B0082", width=28, height=2, font=("Helvetica", 12, "bold"), activebackground="#8A2BE2", command=self.logout).pack(pady=8)
        tk.Label(self.right_panel, text="Order Summary", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 16, "bold")).pack(pady=8)

        # Scrolling container for order items
        order_list_container = tk.Frame(self.right_panel, bg="#E6E6FA")
        order_list_container.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        self.order_canvas = tk.Canvas(order_list_container, bg="#E6E6FA", highlightthickness=0)
        self.order_scrollbar_v = tk.Scrollbar(order_list_container, orient="vertical", command=self.order_canvas.yview)
        self.order_scrollable_frame = tk.Frame(self.order_canvas, bg="#E6E6FA")

        def update_order_scrollregion(event=None):
            self.order_canvas.configure(scrollregion=self.order_canvas.bbox("all"))
            self.order_canvas.itemconfig(frame_window, width=self.order_canvas.winfo_width())

        self.order_scrollable_frame.bind("<Configure>", update_order_scrollregion)
        frame_window = self.order_canvas.create_window((0, 0), window=self.order_scrollable_frame, anchor="nw")
        self.order_canvas.configure(yscrollcommand=self.order_scrollbar_v.set)
        self.order_scrollbar_v.pack(side=tk.RIGHT, fill=tk.Y)
        self.order_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.order_canvas.bind("<Configure>", lambda e: self.order_canvas.itemconfig(frame_window, width=e.width))

        self.order_summary = OrderSummary(self.order_scrollable_frame, self.order_cart.items, self.update_quantity, self.remove_item)
        self.order_summary.pack(fill=tk.BOTH, expand=True)

        self.total_label = tk.Label(self.right_panel, text="Total: ₱0.00", bg="#E6E6FA", fg="#8A2BE2", font=("Helvetica", 14, "bold"))
        self.total_label.pack(pady=8)

        # Action Buttons
        tk.Button(self.right_panel, text="Checkout", bg="#D8BFD8", fg="#4B0082", width=28, height=2, font=("Helvetica", 12, "bold"), activebackground="#8A2BE2", command=self.checkout_order).pack(pady=8)
        tk.Button(self.right_panel, text="Order Log", bg="#D8BFD8", fg="#4B0082", width=28, height=2, font=("Helvetica", 12, "bold"), activebackground="#8A2BE2", command=self.view_order_log).pack(pady=8)
        tk.Button(self.right_panel, text="Analytics / Total Sales", bg="#D8BFD8", fg="#4B0082", width=28, height=2, font=("Helvetica", 12, "bold"), activebackground="#8A2BE2", command=self.show_analytics).pack(pady=8)
        tk.Button(self.right_panel, text="Manage Staff", bg="#D8BFD8", fg="#4B0082", width=28, height=2, font=("Helvetica", 12, "bold"), activebackground="#8A2BE2", command=self.show_staff_window).pack(pady=8)

        self.select_category(self.categories[0])

    def create_admin_ui(self):
            """Popup to create a new admin user."""
            win = tk.Toplevel(self)
            win.title("Create Admin")
            win.geometry("350x220")
            win.configure(bg="#E6E6FA")
            tk.Label(win, text="New Username:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12)).pack(pady=8)
            u_entry = tk.Entry(win, bg="#F3E5F5", fg="#4B0082")
            u_entry.pack(pady=8)
            tk.Label(win, text="New Password:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 12)).pack(pady=8)
            p_entry = tk.Entry(win, show="*", bg="#F3E5F5", fg="#4B0082")
            p_entry.pack(pady=8)
            def create_new_admin():
                username = u_entry.get().strip()
                password = p_entry.get().strip()
                if username and password:
                    self.admin_class.create_admin(username, password)
                    messagebox.showinfo("Success", "Admin account created!")
                    win.destroy()
                else: messagebox.showwarning("Warning", "Please enter username and password")
            tk.Button(win, text="Create", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", command=create_new_admin).pack(pady=12)

    def select_category(self, category):
        """Highlights the selected category button and updates the view."""
        for button in self.category_buttons.values(): button.config(bg="#C0A3E6")
        self.category_buttons[category].config(bg="#8A2BE2")
        self.selected_category = category
        self.show_category(category)

    def show_category(self, category):
        """
        Fetches items from the database and renders the grid.
        Handles the special logic to merge Furniture into Equipment.
        """
        for widget in self.menu_frame.winfo_children(): widget.destroy()
        
        items = self.menu_class.get_items_by_category(category)
        if category == "Equipments":
            # Merges legacy "Furniture" items into "Equipments" view so nothing is hidden
            items += self.menu_class.get_items_by_category("Furniture")
            
        create_category_grid(self.menu_frame, items, category, self.show_item_details_and_add, self.edit_menu_item)

    def show_item_details_and_add(self, item):
        """Shows details (ingredients/dimensions) before adding to cart."""
        name = item[1]
        cat = item[11] if len(item) > 11 else ""
        
        popup = tk.Toplevel(self)
        popup.title(f"Item Details: {name}")
        popup.geometry("450x550")
        popup.configure(bg="#E6E6FA")

        # Layout setup (Scrolling canvas)
        canvas = tk.Canvas(popup, bg="#E6E6FA")
        scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#E6E6FA", padx=15, pady=15)

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((225, 0), window=scroll_frame, anchor="n") 
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        tk.Label(scroll_frame, text=name, bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 16, "bold"), wraplength=380).pack(pady=(0, 10))

        def add_detail_row(label, value):
            if value:
                tk.Label(scroll_frame, text=label, bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold")).pack(anchor="center", pady=(5,0))
                tk.Label(scroll_frame, text=value, bg="#E6E6FA", font=("Helvetica", 10), wraplength=380, justify="center").pack(anchor="center")

        # Show general description
        add_detail_row("Description:", item[4] if len(item) > 4 else "")

        # Show specific details based on category
        if cat in ["Equipments", "Furniture"]:
            add_detail_row("Material:", item[8] if len(item) > 8 else "")
            add_detail_row("Dimensions:", item[9] if len(item) > 9 else "")
            add_detail_row("Capacity:", item[10] if len(item) > 10 else "")
        else:
            add_detail_row("Ingredients:", item[5] if len(item) > 5 else "")
            add_detail_row("Serving Size:", item[6] if len(item) > 6 else "")
            add_detail_row("Preparation:", item[7] if len(item) > 7 else "")

        tk.Frame(scroll_frame, bg="#8A2BE2", height=2).pack(fill="x", pady=15)

        tk.Label(scroll_frame, text="Special Requests / Options:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold")).pack(anchor="center")
        options_entry = tk.Entry(scroll_frame, width=40, bg="#F3E5F5", fg="#4B0082")
        options_entry.pack(pady=5)
        options_entry.focus()

        def confirm():
            opts = options_entry.get().strip()
            self.add_to_order(item, opts)
            popup.destroy()

        tk.Button(scroll_frame, text="Add to Order", bg="#D8BFD8", fg="#4B0082", font=("Helvetica", 12, "bold"), command=confirm).pack(pady=20)

    def add_to_order(self, item, options=""):
        """Adds item to the shopping cart."""
        menu_id, name, price = item[0], item[1], item[2]
        self.order_cart.add_item(menu_id, name, price, options)
        self.refresh_order_summary()

    def refresh_order_summary(self):
        """Redraws the cart list on the right."""
        self.order_summary.refresh()
        self.total_label.config(text=f"Total: ₱{self.order_cart.total():.2f}")

    def update_quantity(self, item_key, qty):
        self.order_cart.update_quantity(item_key, qty)
        self.refresh_order_summary()

    def remove_item(self, item_key):
        self.order_cart.remove_item(item_key)
        self.refresh_order_summary()

    def checkout_order(self):
        """Initiates the checkout process if cart is not empty."""
        if not self.order_cart.items:
            messagebox.showwarning("Warning", "No items in order!")
            return
        customer_name = simpledialog.askstring("Customer Name", "Enter customer name:")
        if not customer_name: return
        customer_id = self.order_workflow.create_customer(customer_name)
        dates = self.order_workflow.generate_schedule_dates()
        
        wnd = CheckoutWindow(
            self,
            dates,
            self.order_cart.total(),
            lambda schedule, payment, order_type, address, theme, venue, notes, svc, delivery, deposit: self._place_order(
                customer_id, schedule, payment, order_type, address, theme, venue, notes, svc, delivery, deposit
            ),
        )
        wnd.grab_set()

    def _place_order(self, customer_id, schedule_date, payment_method, order_type, delivery_address, event_theme, venue, notes, svc, delivery, deposit):
        """Finalizes the order via OrderWorkflow logic."""
        try:
            result = self.order_workflow.place_order(
                customer_id,
                self.order_cart.items,
                schedule_date,
                payment_method,
                order_type,
                delivery_address,
                event_theme,
                venue,
                notes,
                svc,
                delivery,
                deposit
            )
            
            delivery_info = f"\nDelivery Address: {delivery_address}" if order_type == "Delivery" else ""
            
            messagebox.showinfo(
                "Success",
                f"Order placed on {schedule_date}.\n"
                f"Grand Total: ₱{result['total']:.2f}\n"
                f"Deposit Paid: ₱{result['deposit']:.2f}\n"
                f"Balance Remaining: ₱{result['balance']:.2f}\n"
                f"Theme: {event_theme}\n"
                f"Venue: {venue}{delivery_info}",
            )
            self.order_cart.clear()
            self.refresh_order_summary()
        except ValueError as e:
            messagebox.showerror("Order Failed", str(e))

    def view_order_log(self):
        if self.active_window:
            self.active_window.destroy()
        self.active_window = OrderLogWindow(self, self.receipt_workflow, self.menu_class)
        self.active_window.grab_set()

    def show_analytics(self):
        if self.active_window:
            self.active_window.destroy()
        self.active_window = AnalyticsWindow(self, self.analytics_class, self.db)
        self.active_window.grab_set()
    
    def show_staff_window(self):
        if self.active_window:
            self.active_window.destroy()
        self.active_window = StaffWindow(self, self.staff_class)
        self.active_window.grab_set()

    def logout(self):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to log out?")
        if confirm: self.destroy()

    def open_add_menu_window(self):
        self.open_menu_form_window()

    def edit_menu_item(self, item_data):
        self.open_menu_form_window(item_data)

    def open_menu_form_window(self, item_data=None):
        """
        Opens the Add/Edit form.
        Dynamically shows/hides fields based on category (Food vs Equipment).
        """
        is_edit = item_data is not None
        title = "Edit Menu Item" if is_edit else "Add New Menu Item"
        
        win = tk.Toplevel(self)
        win.title(title)
        win.geometry("500x700") 
        win.configure(bg="#E6E6FA")

        canvas = tk.Canvas(win, bg="#E6E6FA", highlightthickness=0)
        scrollbar = tk.Scrollbar(win, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg="#E6E6FA", padx=20, pady=20)

        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw", width=480)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        entries = {}

        # Helper to add standard text fields
        def add_field_to_frame(parent, label, key, default=""):
            tk.Label(parent, text=label, bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10, 0))
            entry = tk.Entry(parent, bg="#F3E5F5", fg="#4B0082")
            entry.insert(0, str(default) if default is not None else "")
            entry.pack(fill=tk.X, pady=(2, 0))
            entries[key] = entry
            return entry

        # --- Top Section: Common Fields ---
        current_cat = item_data[11] if is_edit and len(item_data) > 11 else "Main Courses"
        if current_cat == "Furniture": current_cat = "Equipments"

        tk.Label(form_frame, text="Category", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10, 0))
        cat_cb = ttk.Combobox(form_frame, values=["Appetizers", "Main Courses", "Side Dishes", "Desserts", "Drinks", "Equipments"], state="readonly")
        cat_cb.set(current_cat)
        cat_cb.pack(fill=tk.X, pady=(2, 0))

        add_field_to_frame(form_frame, "Dish/Item Name", "name", item_data[1] if is_edit else "")
        add_field_to_frame(form_frame, "Price", "price", item_data[2] if is_edit else "0.00")
        add_field_to_frame(form_frame, "Stock Quantity", "stock", item_data[3] if is_edit else "0")

        # --- Image Upload Logic ---
        tk.Label(form_frame, text="Item Image:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10, 0))
        
        self.selected_image_path = None
        self.remove_image_var = tk.BooleanVar(value=False)
        existing_img_path = None
        
        # Check for existing image to allow removal
        if is_edit:
            orig_name = item_data[1]
            orig_cat = item_data[11] if len(item_data) > 11 else current_cat
            existing_img_path = get_image_path(orig_name, orig_cat)
            if not existing_img_path and orig_cat == "Furniture":
                 existing_img_path = get_image_path(orig_name, "Equipments")

        image_status_label = tk.Label(form_frame, text="No new image selected", bg="#E6E6FA", fg="#666", font=("Helvetica", 9, "italic"))
        image_status_label.pack(anchor="w")

        if existing_img_path:
            tk.Label(form_frame, text=f"Existing: {os.path.basename(existing_img_path)}", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 8)).pack(anchor="w")
            def mark_remove():
                self.remove_image_var.set(True)
                image_status_label.config(text="Image marked for removal", fg="red")
            tk.Button(form_frame, text="Remove Existing Image", bg="#FFB6C1", fg="#8B0000", font=("Helvetica", 8), command=mark_remove).pack(anchor="w", pady=2)

        def select_image():
            file_path = filedialog.askopenfilename(title="Select Image", filetypes=[("Image Files", "*.jpg *.jpeg *.png *.webp")])
            if file_path:
                self.selected_image_path = file_path
                self.remove_image_var.set(False)
                image_status_label.config(text=f"Selected: {os.path.basename(file_path)}", fg="#4B0082")

        tk.Button(form_frame, text="Choose New Image...", command=select_image, bg="#C0A3E6", fg="#4B0082").pack(anchor="w", pady=5)
        
        # --- Description (Common) ---
        add_field_to_frame(form_frame, "Description", "desc", item_data[4] if is_edit and len(item_data)>4 else "")

        # --- DYNAMIC SECTIONS: FOOD vs EQUIPMENT ---
        food_frame = tk.Frame(form_frame, bg="#E6E6FA")
        equip_frame = tk.Frame(form_frame, bg="#E6E6FA")

        # Fields specific to Food
        add_field_to_frame(food_frame, "Ingredients", "ingr", item_data[5] if is_edit and len(item_data)>5 else "")
        add_field_to_frame(food_frame, "Serving Size", "serv", item_data[6] if is_edit and len(item_data)>6 else "")
        add_field_to_frame(food_frame, "Prep Method", "prep", item_data[7] if is_edit and len(item_data)>7 else "")

        # Fields specific to Equipment
        tk.Label(equip_frame, text="--- Equipment Details ---", bg="#E6E6FA", fg="#666").pack(pady=(10,0), anchor="w")
        add_field_to_frame(equip_frame, "Material", "mat", item_data[8] if is_edit and len(item_data)>8 else "")
        add_field_to_frame(equip_frame, "Dimensions", "dim", item_data[9] if is_edit and len(item_data)>9 else "")
        add_field_to_frame(equip_frame, "Capacity", "cap", item_data[10] if is_edit and len(item_data)>10 else "")

        # Event: Toggle frames based on Category selection
        def toggle_fields(event=None):
            cat = cat_cb.get()
            if cat == "Equipments":
                food_frame.pack_forget()
                equip_frame.pack(fill=tk.X, pady=5)
            else:
                equip_frame.pack_forget()
                food_frame.pack(fill=tk.X, pady=5)

        cat_cb.bind("<<ComboboxSelected>>", toggle_fields)
        
        # Initialize view based on current selection
        toggle_fields()

        def save_item():
            """Handles validation, image saving, and database updates."""
            try:
                cat = cat_cb.get()
                name = entries["name"].get()
                price = float(entries["price"].get())
                stock = int(entries["stock"].get())
                desc = entries["desc"].get()
                
                # Retrieve all fields (some might be empty strings if hidden)
                ingr = entries["ingr"].get()
                serv = entries["serv"].get()
                prep = entries["prep"].get()
                mat = entries["mat"].get()
                dim = entries["dim"].get()
                cap = entries["cap"].get()

                if not name:
                    messagebox.showwarning("Missing Data", "Name is required.")
                    return

                # --- 1. REMOVE IMAGE IF REQUESTED ---
                if self.remove_image_var.get() and existing_img_path:
                    try:
                        if os.path.exists(existing_img_path):
                            os.remove(existing_img_path)
                    except Exception as e:
                        print(f"Error removing image: {e}")

                # --- 2. SAVE NEW IMAGE (WITH CLEANUP) ---
                if self.selected_image_path:
                    folder_map = {
                        "Appetizers": "Appertizer", "Main Courses": "Main Course",
                        "Side Dishes": "Side Dishes", "Desserts": "Desserts",
                        "Drinks": "Drinks", "Equipments": "Equipments" 
                    }
                    target_folder = folder_map.get(cat)
                    if target_folder:
                        base_path = "images"
                        folder_path = os.path.join(base_path, target_folder)
                        if not os.path.exists(folder_path): os.makedirs(folder_path)
                        
                        # Cleanup: Delete old images of any extension to prevent conflicts
                        for ext_to_del in ['.jpg', '.jpeg', '.png', '.webp', '.JPG', '.PNG']:
                            existing_file = os.path.join(folder_path, f"{name}{ext_to_del}")
                            if os.path.exists(existing_file):
                                try:
                                    os.remove(existing_file)
                                except Exception as e:
                                    print(f"Error deleting old file {existing_file}: {e}")

                        # Copy new file
                        _, ext = os.path.splitext(self.selected_image_path)
                        destination = os.path.join(folder_path, f"{name}{ext}")
                        shutil.copy(self.selected_image_path, destination)

                # --- 3. DATABASE UPDATE ---
                if is_edit:
                    menu_id = item_data[0]
                    self.menu_class.update_item_details(menu_id, name, cat, price, stock, desc, ingr, serv, prep, mat, dim, cap)
                    messagebox.showinfo("Success", "Item updated successfully.")
                else:
                    self.menu_class.add_item(name, cat, price, stock, desc, ingr, serv, prep, mat, dim, cap)
                    messagebox.showinfo("Success", "Item added successfully.")
                
                win.destroy()
                if self.selected_category:
                    self.show_category(self.selected_category)
            except ValueError:
                messagebox.showerror("Error", "Price must be a number and Stock must be an integer.")
            except Exception as e:
                messagebox.showerror("Error", f"Database error: {e}")

        tk.Button(form_frame, text="Save Item", bg="#8A2BE2", fg="white", font=("Helvetica", 12, "bold"), command=save_item).pack(pady=20, fill=tk.X)

        if is_edit:
            def delete_item_action():
                if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
                    try:
                        self.menu_class.delete_item(item_data[0])
                        messagebox.showinfo("Success", "Item deleted.")
                        win.destroy()
                        if self.selected_category:
                            self.show_category(self.selected_category)
                    except Exception as e:
                        messagebox.showerror("Error", f"Could not delete item. It might be in use.\nError: {e}")

            tk.Button(form_frame, text="Delete Item", bg="#FF6347", fg="white", font=("Helvetica", 12, "bold"), command=delete_item_action).pack(pady=5, fill=tk.X)