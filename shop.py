import json


def load_json(filename, default_value):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return default_value


def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }


class Shop:
    def __init__(self, username):
        self.username = username
        self.cart = []

    def show_products(self):
        products = load_json("products.json", [])

        if len(products) == 0:
            print("No products available.")
            return

        print("\nID   Name            Price        Quantity")
        print("--------------------------------------------")
        for product in products:
            if product["quantity"] == 0:
                stock_text = "Out of Stock"
            else:
                stock_text = product["quantity"]

            print(f"{product['id']:<4} {product['name']:<15} {product['price']:<12} {stock_text}")

    def add_to_cart(self):
        products = load_json("products.json", [])

        try:
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        # Find product in store
        found_product = None
        for product in products:
            if product["id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Product not found.")
            return

        # Check how many of this product are already in the cart
        in_cart_qty = 0
        cart_item = None
        for item in self.cart:
            if item["product_id"] == product_id:
                in_cart_qty = item["quantity"]
                cart_item = item
                break

        if in_cart_qty + quantity > found_product["quantity"]:
            print("Not enough stock available.")
            return

        # Add to cart (or update quantity if already in cart)
        if cart_item is not None:
            cart_item["quantity"] += quantity
        else:
            self.cart.append({
                "product_id": found_product["id"],
                "name": found_product["name"],
                "quantity": quantity,
                "price": found_product["price"]
            })

        print("Product added to cart successfully.")

    def show_cart(self):
        if len(self.cart) == 0:
            print("Your cart is empty.")
            return

        print("\n========================")
        print("Shopping Cart")
        print("========================")
        print("ID   Name            Qty    Total")
        print("------------------------------------")

        total_price = 0
        for item in self.cart:
            item_total = item["price"] * item["quantity"]
            total_price += item_total
            print(f"{item['product_id']:<4} {item['name']:<15} {item['quantity']:<6} {item_total}")

        print("------------------------------------")
        print(f"Total: {total_price}")
        print("========================")

    def remove_from_cart(self):
        if len(self.cart) == 0:
            print("Your cart is empty.")
            return

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            return

        for item in self.cart:
            if item["product_id"] == product_id:
                self.cart.remove(item)
                print("Product removed from cart.")
                return

        print("Product not found in cart.")

    def checkout(self):
        if len(self.cart) == 0:
            print("Your cart is empty. Cannot checkout.")
            return

        total_price = 0
        for item in self.cart:
            total_price += item["price"] * item["quantity"]

        print("\n========================")
        print("Checkout")
        print("========================")
        print(f"Total Price: {total_price}")

        confirm = input("\nConfirm purchase? (y/n): ").strip().lower()
        if confirm != "y":
            print("Purchase cancelled.")
            return

        products = load_json("products.json", [])

        # Re-check stock for all items before updating
        for item in self.cart:
            found_product = None
            for product in products:
                if product["id"] == item["product_id"]:
                    found_product = product
                    break

            if found_product is None or found_product["quantity"] < item["quantity"]:
                print(f"Not enough stock for {item['name']}. Purchase cancelled.")
                return

        # Reduce stock
        for item in self.cart:
            for product in products:
                if product["id"] == item["product_id"]:
                    product["quantity"] -= item["quantity"]
                    break

        save_json("products.json", products)

        # Save order to orders.json
        orders = load_json("orders.json", [])
        new_order = {
            "username": self.username,
            "products": self.cart.copy(),
            "total": total_price
        }
        orders.append(new_order)
        save_json("orders.json", orders)

        # Clear cart
        self.cart = []
        print("Purchase completed successfully!")

    def purchase_history(self):
        orders = load_json("orders.json", [])

        print("\n========================")
        print("My Purchase History")
        print("========================")

        found = False
        for order in orders:
            if order["username"] == self.username:
                found = True
                for item in order["products"]:
                    item_total = item["price"] * item["quantity"]
                    print(f"Product: {item['name']}")
                    print(f"Quantity: {item['quantity']}")
                    print(f"Total: {item_total}")
                    print("------------------------")

        if not found:
            print("No purchase history found.")

        print("========================")
