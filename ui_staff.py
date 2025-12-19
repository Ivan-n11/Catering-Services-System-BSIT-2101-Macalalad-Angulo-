import tkinter as tk
from tkinter import ttk, messagebox

class StaffWindow(tk.Toplevel):
    """
    Window for managing staff members (Waiters, Chefs, Drivers, etc.).
    Allows Adding, Updating, Deleting, and Searching staff.
    """
    def __init__(self, parent, staff_class):
        super().__init__(parent)
        self.title("Staff Management")
        self.geometry("900x600")
        self.configure(bg="#E6E6FA")
        self.staff_class = staff_class

        tk.Label(self, text="Staff Management", font=("Helvetica", 18, "bold"), bg="#E6E6FA", fg="#4B0082").pack(pady=15)

        # --- ACTION BUTTONS ---
        btn_frame = tk.Frame(self, bg="#E6E6FA")
        btn_frame.pack(fill=tk.X, padx=20, pady=5)

        tk.Button(btn_frame, text="+ Add New Staff", bg="#D8BFD8", fg="#4B0082", font=("Helvetica", 11, "bold"), 
                  command=self.open_add_staff_modal).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Update Selected", bg="#C0A3E6", fg="#4B0082", font=("Helvetica", 11, "bold"), 
                  command=self.open_update_staff_modal).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Delete Selected", bg="#FF6347", fg="white", font=("Helvetica", 11, "bold"), 
                  command=self.delete_staff).pack(side=tk.LEFT, padx=5)

        # --- SEARCH BAR SECTION ---
        search_frame = tk.Frame(self, bg="#E6E6FA")
        search_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(search_frame, text="Search Staff:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11, "bold")).pack(side=tk.LEFT)
        
        self.search_var = tk.StringVar()
        # Trace checks for changes in the text box instantly
        self.search_var.trace_add("write", lambda *args: self.load_staff())
        
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=40, bg="#F3E5F5", fg="#4B0082", font=("Helvetica", 11))
        search_entry.pack(side=tk.LEFT, padx=10)
        # ---------------------------

        # --- TABLE WITH SCROLLBAR ---
        table_container = tk.Frame(self, bg="#E6E6FA")
        table_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Create Scrollbar
        scrollbar = tk.Scrollbar(table_container, orient="vertical")
        
        # Create Treeview
        columns = ("ID", "Name", "Role", "Contact", "Status")
        self.tree = ttk.Treeview(table_container, columns=columns, show="headings", height=15, yscrollcommand=scrollbar.set)
        
        # Configure Scrollbar to move the tree
        scrollbar.config(command=self.tree.yview)
        
        # Pack them (Scrollbar on the right, Tree fills the rest)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Define Columns
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Role", text="Role")
        self.tree.heading("Contact", text="Contact Info")
        self.tree.heading("Status", text="Status")

        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Name", width=200, anchor="w")
        self.tree.column("Role", width=150, anchor="center")
        self.tree.column("Contact", width=150, anchor="center")
        self.tree.column("Status", width=100, anchor="center")

        self.load_staff()

    def load_staff(self):
        """Fetches staff from DB and filters based on search text."""
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        all_staff = self.staff_class.get_all_staff()
        search_text = self.search_var.get().lower().strip()

        for staff in all_staff:
            # staff tuple: (id, name, role, contact, status)
            name = str(staff[1]).lower()
            role = str(staff[2]).lower()
            
            # If search is empty OR matches name OR matches role
            if not search_text or search_text in name or search_text in role:
                self.tree.insert("", "end", values=staff)

    def open_add_staff_modal(self):
        self.open_staff_form()

    def open_update_staff_modal(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a staff member to update.")
            return
        
        item_values = self.tree.item(selected[0])["values"]
        self.open_staff_form(item_values)

    def delete_staff(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a staff member to delete.")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this staff member?"):
            staff_id = self.tree.item(selected[0])["values"][0]
            self.staff_class.delete_staff(staff_id)
            self.load_staff()
            messagebox.showinfo("Success", "Staff member deleted.")

    def open_staff_form(self, existing_data=None):
        modal = tk.Toplevel(self)
        title = "Update Staff" if existing_data else "Add New Staff"
        modal.title(title)
        modal.geometry("400x450")
        modal.configure(bg="#E6E6FA")

        tk.Label(modal, text=title, font=("Helvetica", 14, "bold"), bg="#E6E6FA", fg="#4B0082").pack(pady=15)

        tk.Label(modal, text="Full Name:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11)).pack(pady=5)
        name_entry = tk.Entry(modal, width=30, bg="#F3E5F5", fg="#4B0082")
        name_entry.pack(pady=5)

        tk.Label(modal, text="Role (e.g., Waiter, Chef):", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11)).pack(pady=5)
        role_entry = tk.Entry(modal, width=30, bg="#F3E5F5", fg="#4B0082")
        role_entry.pack(pady=5)

        tk.Label(modal, text="Contact Info:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11)).pack(pady=5)
        contact_entry = tk.Entry(modal, width=30, bg="#F3E5F5", fg="#4B0082")
        contact_entry.pack(pady=5)
        
        status_var = tk.StringVar(value="Active")

        if existing_data:
            name_entry.insert(0, existing_data[1])
            role_entry.insert(0, existing_data[2])
            contact_entry.insert(0, str(existing_data[3]))
            status_var.set(existing_data[4])
            
            tk.Label(modal, text="Status:", bg="#E6E6FA", fg="#4B0082", font=("Helvetica", 11)).pack(pady=5)
            status_cb = ttk.Combobox(modal, textvariable=status_var, values=["Active", "Inactive"], state="readonly")
            status_cb.pack(pady=5)

        def save():
            name = name_entry.get().strip()
            role = role_entry.get().strip()
            contact = contact_entry.get().strip()
            
            if not name or not role:
                messagebox.showwarning("Missing Data", "Name and Role are required.")
                return

            try:
                if existing_data:
                    staff_id = existing_data[0]
                    self.staff_class.update_staff(staff_id, name, role, contact, status_var.get())
                    messagebox.showinfo("Success", "Staff updated successfully!")
                else:
                    self.staff_class.add_staff(name, role, contact)
                    messagebox.showinfo("Success", "Staff added successfully!")
                
                self.load_staff()
                modal.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(modal, text="Save", bg="#8A2BE2", fg="white", font=("Helvetica", 11, "bold"), width=20, command=save).pack(pady=20)