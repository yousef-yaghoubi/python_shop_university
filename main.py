from admin import Admin
from user import User
from shop import Shop


def admin_menu(admin):
    while True:
        print("\n========================")
        print("Admin Panel")
        print("========================")
        print("1. Show Products")
        print("2. Add Product")
        print("3. Delete Product")
        print("4. Update Product")
        print("5. Show Users")
        print("6. Show Purchases")
        print("0. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            admin.show_products()
        elif choice == "2":
            admin.add_product()
        elif choice == "3":
            admin.delete_product()
        elif choice == "4":
            admin.update_product()
        elif choice == "5":
            admin.show_users()
        elif choice == "6":
            admin.show_purchases()
        elif choice == "0":
            print("Logged out from Admin Panel.")
            break
        else:
            print("Invalid choice! Please try again.")


def shop_menu(username):
    shop = Shop(username)

    while True:
        print("\n========================")
        print("Shop Menu")
        print("========================")
        print("1. Show Products")
        print("2. Add to Cart")
        print("3. Show Cart")
        print("4. Remove from Cart")
        print("5. Checkout")
        print("6. Purchase History")
        print("0. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            shop.show_products()
        elif choice == "2":
            shop.add_to_cart()
        elif choice == "3":
            shop.show_cart()
        elif choice == "4":
            shop.remove_from_cart()
        elif choice == "5":
            shop.checkout()
        elif choice == "6":
            shop.purchase_history()
        elif choice == "0":
            print("Logged out.")
            break
        else:
            print("Invalid choice! Please try again.")


def user_menu():
    user = User()

    while True:
        print("\n========================")
        print("User Menu")
        print("========================")
        print("1. Login")
        print("2. Sign Up")
        print("0. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            logged_in_user = user.login()
            if logged_in_user is not None:
                shop_menu(logged_in_user)
        elif choice == "2":
            user.signup()
        elif choice == "0":
            break
        else:
            print("Invalid choice! Please try again.")


def main():
    admin = Admin()

    while True:
        print("\n========================")
        print("Online Shop")
        print("========================")
        print("1. Admin")
        print("2. User")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            if admin.login():
                admin_menu(admin)
        elif choice == "2":
            user_menu()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
