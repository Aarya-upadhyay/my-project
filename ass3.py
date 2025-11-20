""" QUIZ 
    Now we have to update it with QUIZ module in it so user can attempt quiz also.

Quiz App with FILE HANDLING
    1. registration
    2. login (user and admin)
    3. quiz
        3.1 login
        3.2 attempt quiz
            3.2.a category (DSA, DBMS, PYTHON)
                display at least 5-10 question randomly(shuffle)
                at a time 1 question with options
        3.3 score
            enrollment    category    marks/total marks   datetime
        3.4 logout
        3.5 update profile, email, branch, year
            contact, name,
        3.6 profile
    4. exit
"""

import random
import os
from datetime import datetime

USERS_FILE = "users.txt"
SCORES_FILE = "scores.txt"

def load_users():
    users = {}
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            for line in f:
                data = line.strip().split("|")
                if len(data) == 7:
                    enrollment, password, name, email, branch, year, contact = data
                    users[enrollment] = {
                        "password": password,
                        "name": name,
                        "email": email,
                        "branch": branch,
                        "year": year,
                        "contact": contact
                    }
    return users

def save_users(users):
    with open(USERS_FILE, "w") as f:
        for enroll, info in users.items():
            f.write(f"{enroll}|{info['password']}|{info['name']}|{info['email']}|{info['branch']}|{info['year']}|{info['contact']}\n")

def register():
    users = load_users()
    enrollment = input("Enter enrollment number: ")
    if enrollment in users:
        print("Enrollment number already exists. Please try again.")
        return
    password = input("Enter password: ")
    name = input("Enter name: ")
    email = input("Enter email: ")
    branch = input("Enter branch: ")
    year = input("Enter year: ")
    contact = input("Enter contact: ")
    users[enrollment] = {
        "password": password,
        "name": name,
        "email": email,
        "branch": branch,
        "year": year,
        "contact": contact
    }
    save_users(users)
    print("Registration successful!")

def login():
    users = load_users()
    enrollment = input("Enter enrollment number: ")
    password = input("Enter password: ")
    if enrollment in users and users[enrollment]["password"] == password:
        print("Login successful!")
        user_menu(enrollment)
    elif enrollment == "admin" and password == "admin":
        print("Admin login successful!")
        admin_menu()
    else:
        print("Invalid credentials.")

def update_profile(enrollment):
    users = load_users()
    if enrollment not in users:
        print("User not found.")
        return
    print("Leave blank if you do not want to change a field.")
    name = input(f"Name ({users[enrollment]['name']}): ") or users[enrollment]['name']
    email = input(f"Email ({users[enrollment]['email']}): ") or users[enrollment]['email']
    branch = input(f"Branch ({users[enrollment]['branch']}): ") or users[enrollment]['branch']
    year = input(f"Year ({users[enrollment]['year']}): ") or users[enrollment]['year']
    contact = input(f"Contact ({users[enrollment]['contact']}): ") or users[enrollment]['contact']

    users[enrollment].update({
        "name": name,
        "email": email,
        "branch": branch,
        "year": year,
        "contact": contact
    })
    save_users(users)
    print("Profile updated successfully!")

def view_profile(enrollment):
    users = load_users()
    if enrollment in users:
        u = users[enrollment]
        print("Profile Information:")
        print(f"Name: {u['name']}")
        print(f"Email: {u['email']}")
        print(f"Branch: {u['branch']}")
        print(f"Year: {u['year']}")
        print(f"Contact: {u['contact']}")
    else:
        print("User not found.")

def save_score(enrollment, category, marks, total):
    with open(SCORES_FILE, "a") as f:
        f.write(f"{enrollment}|{category}|{marks}/{total}|{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

def view_scores(enrollment):
    if not os.path.exists(SCORES_FILE):
        print("No scores available.")
        return
    print("Your Scores:")
    with open(SCORES_FILE, "r") as f:
        for line in f:
            e, category, score, dt = line.strip().split("|")
            if e == enrollment:
                print(f"Category: {category}, Score: {score}, Date: {dt}")

def attempt_quiz(enrollment):
    questions = {
        "DSA": [
            ("Which data structure uses FIFO?", ["Stack", "Queue", "Tree", "Graph"], "Queue"),
            ("Which sorting has best average case?", ["Bubble", "Insertion", "Merge", "Selection"], "Merge"),
            ("Which traversal is DFS?", ["Level order", "Inorder", "Preorder", "All"], "Preorder"),
            ("Which uses LIFO?", ["Queue", "Stack", "Linked List", "Heap"], "Stack"),
            ("Which is not linear?", ["Array", "Stack", "Queue", "Tree"], "Tree")
        ],
        "DBMS": [
            ("What is SQL?", ["Language", "Software", "Hardware", "None"], "Language"),
            ("Primary key can be?", ["Duplicate", "Unique", "Nullable", "None"], "Unique"),
            ("Normalization removes?", ["Anomalies", "Keys", "Entities", "None"], "Anomalies"),
            ("Which command is DDL?", ["INSERT", "UPDATE", "CREATE", "SELECT"], "CREATE"),
            ("Which model uses entities?", ["ER", "Relational", "Network", "Hierarchical"], "ER")
        ],
        "PYTHON": [
            ("What is Python?", ["Language", "OS", "IDE", "None"], "Language"),
            ("Which defines function?", ["def", "func", "lambda", "None"], "def"),
            ("Type of [1,2,3]?", ["List", "Tuple", "Set", "Dict"], "List"),
            ("Which is immutable?", ["List", "Tuple", "Dict", "Set"], "Tuple"),
            ("Which keyword creates loop?", ["for", "loop", "iterate", "None"], "for")
        ]
    }

    category = input("Enter category (DSA/DBMS/PYTHON): ").upper()
    if category not in questions:
        print("Invalid category.")
        return

    qlist = random.sample(questions[category], len(questions[category]))
    score = 0
    for i, (q, opts, ans) in enumerate(qlist, start=1):
        print(f"Q{i}: {q}")
        for j, opt in enumerate(opts, start=1):
            print(f"{j}. {opt}")
        choice = input("Enter option number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(opts):
            if opts[int(choice)-1] == ans:
                score += 1
    print(f"Your score: {score}/{len(qlist)}")
    save_score(enrollment, category, score, len(qlist))

def user_menu(enrollment):
    while True:
        print("\n1. Attempt Quiz")
        print("2. View Scores")
        print("3. View Profile")
        print("4. Update Profile")
        print("5. Logout")
        ch = input("Enter choice: ")
        if ch == "1":
            attempt_quiz(enrollment)
        elif ch == "2":
            view_scores(enrollment)
        elif ch == "3":
            view_profile(enrollment)
        elif ch == "4":
            update_profile(enrollment)
        elif ch == "5":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

def admin_menu():
    print("All Registered Users:")
    users = load_users()
    for enroll, info in users.items():
        print(f"{enroll}: {info['name']} ({info['email']})")

def main():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        ch = input("Enter choice: ")
        if ch == "1":
            register()
        elif ch == "2":
            login()
        elif ch == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
