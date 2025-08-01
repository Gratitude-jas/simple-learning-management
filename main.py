from users import login, register_user
from quiz import take_quiz
from scores import view_scores
from questions import add_question

while True:
    print("\n🔸 Main Menu 🔸")
    print("1. Login")
    print("2. Register")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        role, username = login()
        if role == "faculty":
            while True:
                print("\n👩‍🏫 Faculty Menu")
                print("1. View Scores")
                print("2. Add Question")
                print("3. Logout")
                sub = input("Choose: ")
                if sub == "1":
                    view_scores()
                elif sub == "2":
                    add_question()
                elif sub == "3":
                    break
                else:
                    print("❌ Invalid choice")
        elif role == "student":
            take_quiz(username)

    elif choice == "2":
        register_user()

    elif choice == "3":
        print("👋 Exiting... Goodbye!")
        break

    else:
        print("❌ Invalid choice")
