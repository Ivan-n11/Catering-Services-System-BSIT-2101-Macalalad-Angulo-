import tkinter as tk

class OrderSummary(tk.Frame):
    def __init__(self, parent, current_order_items, update_quantity_cb, remove_item_cb):
        super().__init__(parent, bg="#E6E6FA")  
        self.current_order_items = current_order_items
        self.update_quantity_cb = update_quantity_cb
        self.remove_item_cb = remove_item_cb
        self.populate()

    def refresh(self):
        self.populate()

    def populate(self):
        for w in self.winfo_children():
            w.destroy()
        
        
        for item_key, data in self.current_order_items.items():
            name, price, qty, options = data
            
            #for better readability
            display_text = f"{name}"
            if options:
                display_text += f"\n[{options}]"
            display_text += f"\n₱{price:.2f}"

            frame = tk.Frame(self, bg="#E6E6FA", bd=2, relief="groove")  
            frame.pack(fill=tk.X, pady=4, padx=2)
            
            
            tk.Button(frame, text="Remove", bg="#D8BFD8", fg="#4B0082", activebackground="#8A2BE2", 
                      font=("Helvetica", 8, "bold"),
                      command=lambda k=item_key: self.remove_item_cb(k)).pack(side=tk.RIGHT, padx=4, pady=5)
            
            
            qty_var = tk.IntVar(value=qty)
            qty_spin = tk.Spinbox(frame, from_=1, to=100, width=4, textvariable=qty_var, bg="#F3E5F5", fg="#8A2BE2",
                                  command=lambda k=item_key, var=qty_var: self._on_qty_change(k, var))  
            qty_spin.pack(side=tk.RIGHT, padx=4, pady=5)
            
            
            tk.Label(frame, text=display_text, bg="#E6E6FA", fg="#4B0082", 
                     anchor="w", justify="left", font=("Helvetica", 9, "bold"), 
                     wraplength=200).pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4, pady=5)

    def _on_qty_change(self, item_key, qty_var):
        try:
            new_qty = int(qty_var.get())
            self.update_quantity_cb(item_key, new_qty)
        except ValueError:
            pass