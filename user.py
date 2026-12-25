from shop import load_json, save_json


class User:
    def signup(self):
        users = load_json("users.json", [])

        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if username == "":
            print("Username cannot be empty.")
            return

        if password == "":
            print("Password cannot be empty.")
            return

        for user in users:
            if user["username"] == username:
                print("This username is already taken.")
                return

        users.append({
            "username": username,
            "password": password
        })
        save_json("users.json", users)
        print("Sign up successful! You can now log in.")

    def login(self):
        users = load_json("users.json", [])

        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        for user in users:
            if user["username"] == username and user["password"] == password:
                print(f"Welcome, {username}!")
                return username

        print("Invalid username or password.")
        return None
