import bcrypt
from datetime import date, timedelta
from backend.data import Database
from abc import ABC, abstractmethod  

class BaseModel:
    """
    Parent class for all models. Handles the direct connection 
    to the database to avoid repeating code.
    """
    def __init__(self, db: Database):
        self._db = db
    
    def execute_query(self, query, params=None, fetch=False):
        """Executes a SQL query and optionally returns the result."""
        return self._db.execute(query, params, fetch)

class User(BaseModel, ABC): 
    """ Abstract base class for any type of user (Admin, Staff, etc.)."""
    def __init__(self, db: Database, username, password=None):
        super().__init__(db)
        self._username = username
        self._password = password

    @abstractmethod 
    def authenticate(self):
        """Force child classes to implement their own login logic."""
        pass 

class Admin(User):
    """Handles Admin account creation and secure login."""
    def __init__(self, db: Database, username=None, password=None):
        super().__init__(db, username, password)

    def create_admin(self, username, password):
        """Hashes the password using bcrypt for security before saving."""
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        self.execute_query(
            "INSERT IGNORE INTO admin (username, password) VALUES (%s,%s)",
            (username, hashed_password.decode('utf-8'))
        )

    def authenticate(self):
        """Verifies the input password against the hashed password in the DB."""
        query_result = self.execute_query(
            "SELECT password FROM admin WHERE username=%s",
            (self._username,),
            fetch=True
        )
        if query_result and query_result[0]:
            stored_hashed_password = query_result[0][0].encode('utf-8')
            if self._password:
                return bcrypt.checkpw(self._password.encode('utf-8'), stored_hashed_password)
        return False

class Customer(BaseModel):
    """Manages customer data."""
    def add_customer(self, name):
        return self.execute_query("INSERT INTO customers (name) VALUES (%s)", (name,))

    def get_customer_by_id(self, customer_id):
        query_result = self.execute_query("SELECT name FROM customers WHERE customer_id=%s", (customer_id,), fetch=True)
        return query_result[0][0] if query_result and query_result[0] else None

class Menu(BaseModel):
    """
    Manages the Inventory (Food items, Equipment, Furniture).
    Handles stock checking and updates.
    """
    def get_items_by_category(self, category):
        """Fetches items for the specific category tab in the UI."""
        return self.execute_query(
            "SELECT menu_id, dish_name, price, stock_quantity, description, ingredients, serving_size, prep_method, material, dimensions, capacity, category "
            "FROM menu WHERE category=%s",
            (category,),
            fetch=True
        ) or []

    def get_all_items_with_stock(self, search=""):
        """Fetches all items, optionally filtered by a search term."""
        query = "SELECT menu_id, dish_name, category, price, stock_quantity, description, ingredients, serving_size, prep_method, material, dimensions, capacity FROM menu"
        params = ()
        if search:
            query += " WHERE dish_name LIKE %s OR category LIKE %s"
            params = (f"%{search}%", f"%{search}%")
        query += " ORDER BY category, dish_name"
        return self.execute_query(query, params, fetch=True) or []

    def update_stock(self, menu_id, new_quantity):
        return self.execute_query(
            "UPDATE menu SET stock_quantity=%s WHERE menu_id=%s",
            (new_quantity, menu_id)
        )
    
    def update_item_details(self, menu_id, name, category, price, stock, desc, ingr, serv, prep, mat, dim, cap):
        """Updates all fields of an item. Used by the Edit form."""
        return self.execute_query(
            "UPDATE menu SET dish_name=%s, category=%s, price=%s, stock_quantity=%s, "
            "description=%s, ingredients=%s, serving_size=%s, prep_method=%s, material=%s, dimensions=%s, capacity=%s "
            "WHERE menu_id=%s",
            (name, category, price, stock, desc, ingr, serv, prep, mat, dim, cap, menu_id)
        )

    def add_item(self, name, category, price, stock, desc, ingr, serv, prep, mat, dim, cap):
        return self.execute_query(
            "INSERT INTO menu (dish_name, category, price, stock_quantity, description, ingredients, serving_size, prep_method, material, dimensions, capacity) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
            (name, category, price, stock, desc, ingr, serv, prep, mat, dim, cap)
        )

    def delete_item(self, menu_id):
        return self.execute_query("DELETE FROM menu WHERE menu_id=%s", (menu_id,))

    def check_stock(self, menu_id):
        """Returns current stock level to verify availability before ordering."""
        res = self.execute_query("SELECT stock_quantity, dish_name FROM menu WHERE menu_id=%s", (menu_id,), fetch=True)
        return res[0] if res else (0, "Unknown Item")

    def decrease_stock(self, menu_id, quantity_to_deduct):
        """Deducts stock when an order is successfully placed."""
        self.execute_query(
            "UPDATE menu SET stock_quantity = stock_quantity - %s WHERE menu_id=%s",
            (quantity_to_deduct, menu_id)
        )

class Orders(BaseModel):
    """Manages the main Order record (Date, Venue, Status)."""
    def add_order(self, customer_id, schedule, event_theme, venue, notes, status="pending"):
        return self.execute_query(
            "INSERT INTO orders (customer_id, schedule, status, event_theme, venue, notes) "
            "VALUES (%s,%s,%s,%s,%s,%s)",
            (customer_id, schedule, status, event_theme, venue, notes)
        )

    def get_order_items(self, order_id):
        """Retrieves the specific dishes/items associated with an order ID."""
        return self.execute_query(
            "SELECT m.dish_name, m.price, od.quantity, COALESCE(od.item_options, '') "
            "FROM order_details od "
            "JOIN menu m ON od.menu_id = m.menu_id "
            "WHERE od.order_id = %s",
            (order_id,),
            fetch=True
        ) or []
    
    def get_order_count(self, schedule_date):
        """
        Counts active orders for a specific date.
        Used to enforce the 'Max 3 Orders Per Day' rule.
        """
        res = self.execute_query(
            "SELECT COUNT(*) FROM orders WHERE schedule=%s AND status != 'canceled'", 
            (schedule_date,), 
            fetch=True
        )
        return res[0][0] if res else 0

class OrderDetails(BaseModel):
    """Links specific menu items to an order."""
    def add_order_detail(self, order_id, menu_id, quantity, item_options=""):
        return self.execute_query(
            "INSERT INTO order_details (order_id, menu_id, quantity, item_options) VALUES (%s,%s,%s,%s)",
            (order_id, menu_id, quantity, item_options)
        )

class Receipts(BaseModel):
    """Manages payments, deposits, and balances."""
    def get_receipts(self, search=""):
        try:
            # Joins multiple tables to get a complete view of the transaction history
            query = (
                "SELECT r.receipt_id, o.order_id, r.amount_paid, r.status, c.name, o.schedule, "
                "COALESCE(r.payment_method, 'N/A'), COALESCE(r.payment_status, 'N/A'), "
                "o.event_theme, o.venue, o.notes, "
                "COALESCE(r.service_charge, 0), COALESCE(r.delivery_fee, 0), "
                "COALESCE(r.deposit, 0), COALESCE(r.remaining_balance, 0) "
                "FROM receipts r "
                "JOIN orders o ON r.order_id=o.order_id "
                "JOIN customers c ON o.customer_id=c.customer_id"
            )
            params = ()
            if search:
                query += " WHERE c.name LIKE %s OR o.order_id LIKE %s"
                params = (f"%{search}%", f"%{search}%")
            result = self.execute_query(query, params, fetch=True)
            return result if result else []
        except Exception as e:
            print(f"Error getting receipts: {e}")
            return []

    def update_status(self, receipt_id, status, payment_method=None, payment_status=None):
        """Updates the financial status. If completed, clears remaining balance."""
        query = "UPDATE receipts SET status=%s"
        params = [status]
        if payment_method:
            query += ", payment_method=%s"
            params.append(payment_method)
        if payment_status:
            query += ", payment_status=%s"
            params.append(payment_status)
            if payment_status == "completed":
                # Automatically mark balance as 0 if status is completed
                query += ", remaining_balance=0, deposit=amount_paid"
        query += " WHERE receipt_id=%s"
        params.append(receipt_id)
        return self.execute_query(query, params)

    def update_financials(self, receipt_id, deposit, balance):
        return self.execute_query(
            "UPDATE receipts SET deposit=%s, remaining_balance=%s WHERE receipt_id=%s",
            (deposit, balance, receipt_id)
        )

class Delivery(BaseModel):
    """Manages delivery addresses and tracking status."""
    def add_delivery(self, order_id, status="pending", delivery_address=None, delivery_date=None):
        return self.execute_query(
            "INSERT INTO deliveries (order_id, status, delivery_date, delivery_address) VALUES (%s,%s,%s,%s)",
            (order_id, status, delivery_date, delivery_address)
        )

    def update_delivery_status(self, delivery_id, status, delivery_address=None):
        query = "UPDATE deliveries SET status=%s"
        params = [status]
        if delivery_address:
            query += ", delivery_address=%s"
            params.append(delivery_address)
        query += " WHERE delivery_id=%s"
        params.append(delivery_id)
        return self.execute_query(query, params)

    def get_delivery_by_order(self, order_id):
        try:
            result = self.execute_query(
                "SELECT delivery_id, order_id, status, delivery_date, "
                "COALESCE(delivery_address, '') as delivery_address FROM deliveries WHERE order_id=%s",
                (order_id,),
                fetch=True
            )
            return result[0] if result else None
        except Exception:
            return None

class Feedback(BaseModel):
    """Manages customer ratings and reviews."""
    def add_feedback(self, order_id, rating, comments=""):
        return self.execute_query(
            "INSERT INTO feedback (order_id, rating, comments) VALUES (%s,%s,%s)",
            (order_id, rating, comments)
        )

    def get_feedback_by_order(self, order_id):
        result = self.execute_query(
            "SELECT rating, comments FROM feedback WHERE order_id=%s",
            (order_id,),
            fetch=True
        )
        return result[0] if result else None

class Analytics(BaseModel):
    """Handles data aggregation for the dashboard charts and summaries."""
    def summary(self):
        try:
            total_orders = self._get_count("orders")
            successful = self._get_count("receipts", "status='successful'")
            pending = self._get_count("orders", "status='pending'")
            canceled = self._get_count("receipts", "status='canceled'")
            return total_orders, successful, pending, canceled
        except Exception as e:
            return 0, 0, 0, 0

    def _get_count(self, table, condition=None):
        query = f"SELECT COUNT(*) FROM {table}"
        if condition:
            query += f" WHERE {condition}"
        res = self.execute_query(query, fetch=True)
        return res[0][0] if res else 0

    def total_sales(self):
        res = self.execute_query("SELECT SUM(amount_paid) FROM receipts WHERE status='successful'", fetch=True)
        return res[0][0] if res and res[0][0] else 0.0

    def average_rating(self):
        res = self.execute_query("SELECT AVG(rating) FROM feedback", fetch=True)
        return res[0][0] if res and res[0][0] else 0.0

    def popular_items(self):
        return self.execute_query(
            "SELECT m.dish_name, SUM(od.quantity) as total_qty FROM order_details od "
            "JOIN menu m ON od.menu_id = m.menu_id GROUP BY m.menu_id ORDER BY total_qty DESC LIMIT 5",
            fetch=True
        ) or []
    
    def delivery_summary(self):
        pending = self._get_count("deliveries", "status='pending'")
        transit = self._get_count("deliveries", "status='in transit'")
        delivered = self._get_count("deliveries", "status='delivered'")
        return pending, transit, delivered

    def payment_summary(self):
        completed = self._get_count("receipts", "payment_status='completed'")
        pending = self._get_count("receipts", "payment_status='pending'")
        return completed, pending

    def feedback_summary(self):
        count = self._get_count("feedback")
        avg = self.average_rating()
        return count, avg
    
class Staff(BaseModel):
    """Manages employee records (CRUD operations)."""
    def __init__(self, db: Database):
        super().__init__(db)
        # Ensure the table exists on startup
        self.execute_query("""
            CREATE TABLE IF NOT EXISTS staff (
                staff_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                role VARCHAR(50) NOT NULL,
                contact VARCHAR(50),
                status VARCHAR(20) DEFAULT 'Active'
            )
        """)

    def add_staff(self, name, role, contact):
        self.execute_query(
            "INSERT INTO staff (name, role, contact, status) VALUES (%s, %s, %s, 'Active')",
            (name, role, contact)
        )

    def get_all_staff(self):
        return self.execute_query("SELECT * FROM staff ORDER BY status, name", fetch=True)

    def update_staff(self, staff_id, name, role, contact, status):
        self.execute_query(
            "UPDATE staff SET name=%s, role=%s, contact=%s, status=%s WHERE staff_id=%s",
            (name, role, contact, status, staff_id)
        )

    def delete_staff(self, staff_id):
        self.execute_query("DELETE FROM staff WHERE staff_id=%s", (staff_id,))

class OrderCart:
    """
    In-memory shopping cart.
    Stores items temporarily before they are saved to the database.
    """
    def __init__(self):
        self.items = {} 

    def add_item(self, menu_id, name, price, options=""):
        # Uses a tuple (menu_id, options) as key to distinguish same items with different requests
        key = (menu_id, options)
        if key in self.items:
            current = self.items[key]
            self.items[key] = (current[0], current[1], current[2] + 1, current[3])
        else:
            self.items[key] = (name, price, 1, options)

    def update_quantity(self, key, quantity):
        if key in self.items and quantity > 0:
            current = self.items[key]
            self.items[key] = (current[0], current[1], quantity, current[3])

    def remove_item(self, key):
        if key in self.items:
            del self.items[key]

    def total(self):
        return sum(item[1] * item[2] for item in self.items.values())

    def clear(self):
        """Clears the dictionary in place to maintain reference integrity."""
        self.items.clear()

class OrderWorkflow:
    """
    Coordinator class. Handles the complex process of creating an order,
    which involves multiple database tables (Customer, Order, Details, Receipt, Delivery).
    """
    def __init__(self, db, customer_cls, orders_cls, details_cls, delivery_cls, menu_cls):
        self.db = db
        self.customers = customer_cls
        self.orders = orders_cls
        self.details = details_cls
        self.deliveries = delivery_cls
        self.menu = menu_cls 

    def create_customer(self, name):
        self.customers.add_customer(name)
        return self.db.execute("SELECT LAST_INSERT_ID()", fetch=True)[0][0]

    def generate_schedule_dates(self):
        """
        Generates available dates for the next 2 years (730 days).
        Checks the database to hide dates that are fully booked (3 orders/day).
        """
        available_dates = []
        today = date.today()
        
        for i in range(1, 731): 
            target_date = today + timedelta(days=i)
            d_str = target_date.strftime("%Y-%m-%d")
            
            # Check capacity
            order_count = self.orders.get_order_count(d_str)
            
            # Only allow if under the limit
            if order_count < 3:
                available_dates.append(d_str)
                
        return available_dates

    def place_order(self, customer_id, cart_items, schedule_date, payment_method, order_type, 
                    delivery_address, event_theme, venue, notes, service_charge, delivery_fee, deposit):
        """
        Main Transaction Method.
        1. Validates Date Capacity.
        2. Validates Stock.
        3. Creates Order Records.
        4. Deducts Stock.
        """
        
        # 1. Validation: Capacity
        current_orders = self.orders.get_order_count(schedule_date)
        if current_orders >= 3:
             raise ValueError(f"Sorry, the date {schedule_date} is already fully booked (Max 3 orders allowed).")

        # 2. Validation: Stock
        for key, data in cart_items.items():
            menu_id = key[0]
            qty_needed = data[2]
            stock_data = self.menu.check_stock(menu_id)
            if not stock_data or stock_data[0] < qty_needed:
                raise ValueError(f"Not enough stock for {data[0]}. Available: {stock_data[0]}")

        # 3. Create Order
        self.orders.add_order(customer_id, schedule_date, event_theme, venue, notes, status="pending")
        order_id = self.db.execute("SELECT LAST_INSERT_ID()", fetch=True)[0][0]

        subtotal = 0
        # 4. Add Items and Deduct Stock
        for key, data in cart_items.items():
            menu_id = key[0]
            qty = data[2]
            price = data[1]
            options = data[3]
            subtotal += (price * qty)
            self.details.add_order_detail(order_id, menu_id, qty, options)
            self.menu.decrease_stock(menu_id, qty)

        # 5. Financials
        svc_amt = subtotal * (service_charge / 100)
        grand_total = subtotal + svc_amt + delivery_fee
        remaining_balance = grand_total - deposit

        self.db.execute(
            "INSERT INTO receipts (order_id, amount_paid, payment_method, status, payment_status, service_charge, delivery_fee, deposit, remaining_balance) "
            "VALUES (%s, %s, %s, 'successful', 'pending', %s, %s, %s, %s)",
            (order_id, grand_total, payment_method, svc_amt, delivery_fee, deposit, remaining_balance)
        )
        
        # 6. Delivery
        if order_type == "Delivery":
            self.deliveries.add_delivery(order_id, status="pending", delivery_address=delivery_address, delivery_date=schedule_date)
            
        return {
            "order_id": order_id, 
            "total": grand_total, 
            "deposit": deposit,
            "balance": remaining_balance
        }

class ReceiptWorkflow:
    """Coordinator class for the Admin/Management window."""
    def __init__(self, db, receipts_cls, orders_cls, delivery_cls, feedback_cls):
        self.db = db
        self._receipts = receipts_cls
        self._orders = orders_cls
        self._deliveries = delivery_cls
        self._feedback = feedback_cls

    def list_receipts(self, search=""):
        """Compiles data from receipts, deliveries, and feedback into a single list."""
        raw_data = self._receipts.get_receipts(search)
        formatted = []
        for r in raw_data:
            
            d_stat = "N/A"
            d_addr = ""
            delivery = self._deliveries.get_delivery_by_order(r[1])
            if delivery:
                d_stat = delivery[2]
                d_addr = delivery[4]

            fb = self._feedback.get_feedback_by_order(r[1])
            rating = fb[0] if fb else "N/A"

            formatted.append({
                "receipt_id": r[0],
                "order_id": r[1],
                "amount": r[2],
                "status": r[3],
                "customer": r[4],
                "schedule": r[5],
                "payment_method": r[6],
                "payment_status": r[7],
                "theme": r[8],
                "venue": r[9],
                "notes": r[10],
                "service_charge": r[11],
                "delivery_fee": r[12],
                "deposit": r[13],
                "remaining_balance": r[14],
                "delivery_status": d_stat,
                "delivery_address": d_addr,
                "rating": rating
            })
        return formatted

    def delivery_details(self, order_id):
        return self._deliveries.get_delivery_by_order(order_id)

    def update_status(self, receipt_id, order_id, schedule_date, order_status, payment_status, delivery_status=None, delivery_address=None):
        """
        Updates the status of an order. 
        Includes a check to prevent moving an order to a date that is already full.
        """
        
        # Check current schedule
        curr_order_info = self.db.execute("SELECT schedule FROM orders WHERE order_id=%s", (order_id,), fetch=True)
        current_schedule = curr_order_info[0][0] if curr_order_info else None

        # If date is changing, verify the new date isn't overbooked
        if str(current_schedule) != str(schedule_date):
            count = self._orders.get_order_count(schedule_date)
            if count >= 3:
                raise ValueError(f"Rescheduling failed: {schedule_date} is fully booked (3/3 orders).")

        # Proceed with updates
        self._receipts.update_status(receipt_id, order_status, payment_status=payment_status)
        self.db.execute("UPDATE orders SET status=%s WHERE order_id=%s", (order_status, order_id))
        self.db.execute("UPDATE orders SET schedule=%s WHERE order_id=%s", (schedule_date, order_id))
        
        # Update delivery logic
        delivery_status = delivery_status or None
        delivery_address = (delivery_address or "").strip() or None
        delivery = self._deliveries.get_delivery_by_order(order_id)
        
        if delivery:
            curr_status = delivery[2]
            self._deliveries.update_delivery_status(delivery[0], delivery_status or curr_status, delivery_address)
        else:
            if delivery_status in ("pending", "in transit", "delivered", "canceled", "failed") or delivery_address:
                self._deliveries.add_delivery(order_id, status=delivery_status or "pending", delivery_address=delivery_address, delivery_date=schedule_date)

    def update_financials(self, receipt_id, deposit, balance):
        self._receipts.update_financials(receipt_id, deposit, balance)

    def add_feedback(self, order_id, rating, comments):
        self._feedback.add_feedback(order_id, rating, comments)

    def delete_order(self, order_id, receipt_id):
        """Cascading delete for all records associated with an order."""
        self.db.execute("DELETE FROM order_details WHERE order_id=%s", (order_id,))
        self.db.execute("DELETE FROM receipts WHERE receipt_id=%s", (receipt_id,))
        self.db.execute("DELETE FROM deliveries WHERE order_id=%s", (order_id,)) 
        self.db.execute("DELETE FROM orders WHERE order_id=%s", (order_id,))

    def order_items(self, order_id):
        return self._orders.get_order_items(order_id)