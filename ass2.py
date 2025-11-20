logged_user = ''
logged = False
students = {}  # store all student records


def register():
    global students
    print("\n----- Student Registration -----")
    username = input("Enter username: ")
    if username in students:
        print("Username already exists! Try another one.")
        return

    password = input("Enter password: ")
    name = input("Enter full name: ")
    roll_no = input("Enter roll number: ")
    course = input("Enter course name: ")
    branch = input("Enter branch: ")
    year = input("Enter year: ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")
    address = input("Enter address: ")
    dob = input("Enter date of birth (DD/MM/YYYY): ")

    students[username] = {
        "password": password,
        "name": name,
        "roll_no": roll_no,
        "course": course,
        "branch": branch,
        "year": year,
        "email": email,
        "phone": phone,
        "address": address,
        "dob": dob
    }

    print("\nRegistration successful! Please login now.")


def login():
    global logged, logged_user
    print("\n----- Student Login -----")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in students and students[username]["password"] == password:
        logged = True
        logged_user = username
        print(f"\nWelcome, {students[username]['name']}! You are now logged in.\n")
    else:
        print("\nInvalid username or password.")


def show_profile():
    global logged_user, logged
    if not logged:
        print("\nPlease login first to view your profile.")
        return

    user = students[logged_user]
    print("\n----- Student Profile -----")
    for key, value in user.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")


def update_profile():
    global logged_user, logged
    if not logged:
        print("\nPlease login first to update profile.")
        return

    user = students[logged_user]
    print("\n----- Update Profile -----")
    print("Leave blank to keep existing values.\n")

    for field in user:
        if field != "password":
            new_value = input(f"Enter new {field} (current: {user[field]}): ")
            if new_value.strip():
                user[field] = new_value

    students[logged_user] = user
    print("\nProfile updated successfully.")


def logout():
    global logged, logged_user
    if not logged:
        print("\nNo user is logged in.")
    else:
        print(f"\n{students[logged_user]['name']} has been logged out.")
        logged = False
        logged_user = ''


def terminate():
    print("\nExiting the system... Goodbye!")
    exit()


def main():
    while True:
        print("\n===== LNCT Student Management System =====")
        print("1. Register")
        print("2. Login")
        print("3. Show Profile")
        print("4. Update Profile")
        print("5. Logout")
        print("6. Exit")

        choice = input("Select option (1/2/3/4/5/6): ")

        if choice == '1':
            register()
        elif choice == '2':
            login()
        elif choice == '3':
            show_profile()
        elif choice == '4':
            update_profile()
        elif choice == '5':
            logout()
        elif choice == '6':
            terminate()
        else:
            print("\nInvalid choice! Please select a valid option.")


# Start program
main()
