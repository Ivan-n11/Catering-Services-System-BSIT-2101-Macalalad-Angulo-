import tkinter as tk
from PIL import Image, ImageTk
import os

def get_image_path(dish_name, category):
    category_folders = {
        "Appetizers": "Appertizer",
        "Main Courses": "Main Course",
        "Side Dishes": "Side Dishes",
        "Desserts": "Desserts",
        "Drinks": "Drinks",
        "Equipments": "Equipments" 
    }

    folder = category_folders.get(category, "")
    if not folder:
        return None

    name_mappings = {
        "Buffalo Cauliflower Wings": "Buffalo Cauliflower Recipe",
        "Bruschetta": "Brus",
        "Lechen Flan": "Leche Flan",
        "Coca-cola": "Coca-Cola",
        "Chicken Parm Pasta": "Chicken Parm Pasta",
        "Tokwa't Baboy": "Tokwa't Baboy",
        "Chicken Cordon Bleu": "Chicken Cordon Bleu"
    }

    search_name = name_mappings.get(dish_name, dish_name)

    extensions = ['.jpg', '.jpeg', '.png', '.webp', '.JPG', '.PNG']

    for ext in extensions:
        image_path = f"images/{folder}/{search_name}{ext}"
        if os.path.exists(image_path):
            return image_path

    name_variations = [
        search_name.replace("'", ""),  
        search_name.replace("'", "t"),  
    ]

    for name_var in name_variations:
        for ext in extensions:
            image_path = f"images/{folder}/{name_var}{ext}"
            if os.path.exists(image_path):
                return image_path

def create_category_grid(parent, items, category, add_callback, edit_callback=None, columns=5):
    # Create a canvas and scrollbar for scrolling
    canvas = tk.Canvas(parent, bg="#F3E5F5", highlightthickness=0)
    scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#F3E5F5")

    # Bind the frame to update scroll region
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    # Pack the canvas and scrollbar
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    # Grid items inside the scrollable_frame
    row, col = 0, 0
    for item in items:
        # item structure based on function.py: 
        # [0]menu_id, [1]name, [2]price, [3]stock_quantity, ...
        
        item_frame = tk.Frame(scrollable_frame, bg="white", bd=2, relief="groove", padx=5, pady=5, width=200, height=220)
        item_frame.grid(row=row, column=col, padx=10, pady=10)

        image_path = get_image_path(item[1], category)
        if image_path:
            try:
                img = Image.open(image_path)
                img = img.resize((120, 80), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)

                img_label = tk.Label(item_frame, image=photo, bg="white")
                img_label.image = photo  
                img_label.pack(pady=2)
            except Exception as e:
                tk.Label(item_frame, text="Image\nError", bg="#C0A3E6", width=15, height=5, font=("Helvetica", 8)).pack(pady=2)
        else:
            tk.Label(item_frame, text="No Image\nAvailable", bg="#C0A3E6", width=15, height=5, font=("Helvetica", 8)).pack(pady=2)

        # Dish Name
        tk.Label(item_frame, text=item[1], bg="white", font=("Helvetica", 10, "bold"), wraplength=180, justify="center").pack(pady=2)
        
        # Price
        tk.Label(item_frame, text=f"₱{item[2]:.2f}", bg="white", font=("Helvetica", 11)).pack(pady=1)

        # STOCK DISPLAY
        stock_qty = item[3]
        if stock_qty > 0:
            stock_text = f"Stock: {stock_qty}"
            stock_color = "#2E7D32"
        else:
            stock_text = "Out of Stock"
            stock_color = "#D32F2F" 

        tk.Label(item_frame, text=stock_text, bg="white", fg=stock_color, font=("Helvetica", 9, "bold")).pack(pady=1)
        # -------------------------------

        # Button Frame to hold Add and Edit
        btn_frame = tk.Frame(item_frame, bg="white")
        btn_frame.pack(pady=3)
        
        # Only enable the Add button if there is stock
        state = tk.NORMAL if stock_qty > 0 else tk.DISABLED
        tk.Button(btn_frame, text="Add", bg="#C0A3E6", fg="#4B0082", font=("Helvetica", 9, "bold"),
                  state=state, command=lambda i=item: add_callback(i)).pack(side=tk.LEFT, padx=2)
        
        if edit_callback:
            tk.Button(btn_frame, text="Edit", bg="#E0E0E0", fg="black", font=("Helvetica", 9),
                      command=lambda i=item: edit_callback(i)).pack(side=tk.LEFT, padx=2)

        col += 1
        if col >= columns:
            col = 0
            row += 1