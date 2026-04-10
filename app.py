#This imports required modules. sys is used to read command-line arguments, 
#while the other imports bring in functions you already wrote for file handling and email validation.

import sys
from file_handler import add_student, get_all_students
from utils import is_valid_email           

#This function handles adding a new student. It asks the user for name, email, and course using input().
#The name and course are cleaned using .strip() and formatted using .title().
#For email, it uses a loop that keeps asking the user until a valid email is entered.
#This validation is done using the is_valid_email() function from utils.py.
#Once valid data is collected, a dictionary is created to store the student details, 
#and add_student() is called to save it into the CSV file. Finally, a success message is printed.

def add():
    name = input("Name: ").strip().title()

    while True:
        email = input("Email: ").strip()
        if is_valid_email(email):
            break
        print("Invalid email, try again.")

    course = input("Course: ").strip().title()

    student = {
        "name": name,
        "email": email,
        "course": course
    }

    add_student(student)
    print("✅ Student added successfully!")

#This function retrieves all students using get_all_students(). If the list is empty, it prints a message saying no students are found.
#Otherwise, it loops through each student and prints their details in a readable format.

def view():
    students = get_all_students()

    if not students:
        print("No students found.")
        return

    for s in students:
        print(f"{s['name']} | {s['email']} | {s['course']}")

#This function searches for students by name. It gets all students and loops through them.
#For each student, it checks if the search query exists inside the student’s name (case-insensitive comparison).
#If a match is found, it prints the student details and marks that something was found.
#If no match is found after the loop, it prints a message saying no matching student was found

def search(query):
    students = get_all_students()
    found = False

    for s in students:
        if query.lower() in s["name"].lower():
            print(f"{s['name']} | {s['email']} | {s['course']}")
            found = True

    if not found:
        print("No matching student found.")

#This is the core controller of your program. It checks the command-line arguments using sys.argv.
#If no command is provided, it prints usage instructions and exits.
#Otherwise, it reads the command (like add, view, or search) and decides which function to call.
#If the command is add, it calls add(). If it is view, it calls view().
#If it is search, it also checks whether a search term is provided; if not, it shows usage and exits.
#If everything is correct, it calls search() with the provided argument.
#If the command doesn’t match any known option, it prints “Invalid command”.

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py [add/view/search]")
        sys.exit()

    command = sys.argv[1]

    if command == "add":
        add()
    elif command == "view":
        view()
    elif command == "search":
        if len(sys.argv) < 3:
            print("Usage: python app.py search <name>")
            sys.exit()
        search(sys.argv[2])
    else:
        print("Invalid command")


if __name__ == "__main__":
    main()