from shop import Product, load_json, save_json


class Admin:
    def login(self):
        admin_data = load_json("admin.json", None)

        if admin_data is None:
            print("Error: admin.json file not found or invalid.")
            return False

        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        if username == admin_data.get("username") and password == admin_data.get("password"):
            print("Admin login successful!")
            return True
        else:
            print("Invalid admin username or password.")
            return False

    def show_products(self):
        products = load_json("products.json", [])

        if len(products) == 0:
            print("No products available.")
            return

        print("\nID   Name            Price        Quantity")
        print("--------------------------------------------")
        for product in products:
            print(f"{product['id']:<4} {product['name']:<15} {product['price']:<12} {product['quantity']}")

    def add_product(self):
        products = load_json("products.json", [])

        name = input("Enter product name: ").strip()
        if name == "":
            print("Product name cannot be empty.")
            return

        try:
            price = int(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
        except ValueError:
            print("Invalid input! Price and quantity must be numbers.")
            return

        if price <= 0:
            print("Price must be greater than zero.")
            return

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

        # Generate a unique ID automatically
        if len(products) == 0:
            new_id = 1
        else:
            max_id = 0
            for product in products:
                if product["id"] > max_id:
                    max_id = product["id"]
            new_id = max_id + 1

        new_product = Product(new_id, name, price, quantity)
        products.append(new_product.to_dict())
        save_json("products.json", products)

        print(f"Product '{name}' added successfully with ID {new_id}.")

    def delete_product(self):
        products = load_json("products.json", [])

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            return

        for product in products:
            if product["id"] == product_id:
                products.remove(product)
                save_json("products.json", products)
                print("Product deleted successfully.")
                return

        print("Product not found.")

    def update_product(self):
        products = load_json("products.json", [])

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            return

        found_product = None
        for product in products:
            if product["id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Product not found.")
            return

        while True:
            print("\n1. Update Name")
            print("2. Update Price")
            print("3. Update Quantity")
            print("4. Back")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                new_name = input("Enter new product name: ").strip()
                if new_name == "":
                    print("Product name cannot be empty.")
                else:
                    found_product["name"] = new_name
                    save_json("products.json", products)
                    print("Product name updated.")

            elif choice == "2":
                try:
                    new_price = int(input("Enter new product price: "))
                except ValueError:
                    print("Invalid input! Price must be a number.")
                    continue

                if new_price <= 0:
                    print("Price must be greater than zero.")
                else:
                    found_product["price"] = new_price
                    save_json("products.json", products)
                    print("Product price updated.")

            elif choice == "3":
                try:
                    new_quantity = int(input("Enter new product quantity: "))
                except ValueError:
                    print("Invalid input! Quantity must be a number.")
                    continue

                if new_quantity < 0:
                    print("Quantity cannot be negative.")
                else:
                    found_product["quantity"] = new_quantity
                    save_json("products.json", products)
                    print("Product quantity updated.")

            elif choice == "4":
                break
            else:
                print("Invalid choice! Please try again.")

    def show_users(self):
        users = load_json("users.json", [])

        print("\n========================")
        print("Registered Users")
        print("========================")

        if len(users) == 0:
            print("No registered users.")
            return

        for i in range(len(users)):
            print(f"{i + 1}. {users[i]['username']}")

    def show_purchases(self):
        orders = load_json("orders.json", [])

        print("\n========================")
        print("Purchase History")
        print("========================")

        if len(orders) == 0:
            print("No purchases found.")
            print("========================")
            return

        for order in orders:
            for item in order["products"]:
                item_total = item["price"] * item["quantity"]
                print(f"Username: {order['username']}")
                print(f"Product: {item['name']}")
                print(f"Quantity: {item['quantity']}")
                print(f"Total: {item_total}")
                print("------------------------")

        print("========================")
