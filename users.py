import json
import os

def register_user():
    username = input("Choose a username: ")
    password = input("Choose a password: ")
    role = input("Role (student/faculty): ").lower()

    if role not in ["student", "faculty"]:
        print("❌ Invalid role. Must be 'student' or 'faculty'.")
        return

    # Load existing users
    if os.path.exists("data/users.json"):
        with open("data/users.json") as f:
            users = json.load(f)
    else:
        users = []

    # Check for duplicate username
    for user in users:
        if user["username"] == username:
            print("❌ Username already exists.")
            return

    # Add new user
    users.append({
        "username": username,
        "password": password,
        "role": role
    })

    with open("data/users.json", "w") as f:
        json.dump(users, f, indent=4)

    print(f"✅ User '{username}' registered successfully as {role}.")
def login():
    username = input("Username: ")
    password = input("Password: ")

    with open("data/users.json") as f:
        users = json.load(f)

    for user in users:
        if user["username"] == username and user["password"] == password:
            print(f"\n✅ Login successful as {user['role'].capitalize()}")
            return user["role"], username

    print("❌ Invalid credentials")
    return None, None
