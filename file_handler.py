FILE_NAME = "students.csv"     #creates a variable that stores the name of the file where all student data will be saved
#Instead of hardcoding "students.csv" everywhere in the program, this makes it reusable and easy to change later.

def add_student(student):                              #defines a function that takes one parameter called student, which in our case is a dictionary containing keys like "name", "email", and "course".
    with open(FILE_NAME, "a") as file:                 #opens the file students.csv in append mode ("a"), which means new data will be added to the end of the file instead of overwriting existing data. The with keyword ensures that the file is automatically closed after the block finishes, which is safer and prevents file corruption.
        file.write(f"{student['name']},{student['email']},{student['course']}\n")    #takes the student dictionary and converts it into a single line of text in CSV format. It accesses each value using dictionary keys (student['name'], etc.), joins them with commas, and adds a newline \n at the end so that each student is stored on a separate line in the file.


def get_all_students():         #this defines a function that will read all the data from the file and return it as a list of student dictionaries.
    students = []               #creates an empty list that will eventually store all student records after reading from the file.

    try:                                                  #this means the program will attempt to execute the code inside it, but if something goes wrong (like the file not existing), it won’t crash.
        with open(FILE_NAME, "r") as file:                 #opens the file in read mode ("r"), meaning we are only reading data from it, not modifying it.
            for line in file:
                name, email, course = line.strip().split(",")  #first removes extra whitespace or newline characters from the line using .strip(), then splits the string into parts wherever there is a comma using .split(","). The result is a list of three values, which are unpacked into variables name, email, and course.
                student = {                                  #creates a dictionary for that student using the extracted values, essentially converting the CSV line back into structured data.
                    "name": name,
                    "email": email,
                    "course": course
                }
                students.append(student)       #adds this dictionary to the students list so that all students are collected together.
    except FileNotFoundError:                #means that if the file students.csv does not exist, Python will raise a FileNotFoundError, but instead of crashing, the program will simply ignore it and continue. The pass keyword means “do nothing.”
        pass

    return students                     #returns the list of all student dictionaries collected from the file. If the file didn’t exist or was empty, this will simply return an empty list.