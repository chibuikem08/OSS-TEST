import json
import os

STUDENT_FILE = "students.json"
ADMIN = {"name": "ADMIN", "password": "1234"}  


def load_students():
    """Load the student list from disk, if it exists."""
    if os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_students(students):
    """Save the current student list to disk."""
    with open(STUDENT_FILE, "w") as f:
        json.dump(students, f, indent=4)


STUDENT_LIST = load_students()


class Student:
    # The main dashboard
    def viewdashboard(self, name, password):
        if name == ADMIN["name"] and password == str(ADMIN["password"]):
            print(f"""Welcome {name}! What do you want to do?
1. View Students
2. Search for a Student
3. Create a new Student
4. Edit student details
5. Delete a student""")
            return True
        else:
            print("Invalid admin credentials.")
            return False

    def viewStudents(self):
        if not STUDENT_LIST:
            print("No students found.")
            return
        for student in STUDENT_LIST:
            print(student)

    def searchStudent(self, student_id):
        for student in STUDENT_LIST:
            if student["Student ID"] == student_id:
                print(student)
                return student
        print("Student not found.")
        return None

    # Creates a new Student
    def createStudent(self, first_name, last_name, student_id):
        new_student = {
            "Firstname": first_name,
            "Lastname": last_name,
            "Student ID": student_id
        }
        STUDENT_LIST.append(new_student)
        save_students(STUDENT_LIST)
        print("Student created successfully.")

    def editStudentDetails(self, name, password, student_id):
        if not (name == ADMIN["name"] and password == str(ADMIN["password"])):
            print("Invalid admin credentials.")
            return

        student = None
        for s in STUDENT_LIST:
            if s["Student ID"] == student_id:
                student = s
                break

        if student is None:
            print("Student not found.")
            return

        print("""ENTER THE NUMBER OF THE FIELD YOU WANT TO EDIT
1. Firstname
2. Lastname
3. Student ID""")
        choice = input("Enter the number: ")

        if choice == "1":
            student["Firstname"] = input("Enter new firstname: ")
        elif choice == "2":
            student["Lastname"] = input("Enter new lastname: ")
        elif choice == "3":
            student["Student ID"] = input("Enter new Student ID: ")
        else:
            print("Number out of range")
            return

        save_students(STUDENT_LIST)
        print("Student updated successfully.")

    # New: deletes a student by ID
    def deleteStudent(self, name, password, student_id):
        if not (name == ADMIN["name"] and password == str(ADMIN["password"])):
            print("Invalid admin credentials.")
            return

        for s in STUDENT_LIST:
            if s["Student ID"] == student_id:
                STUDENT_LIST.remove(s)
                save_students(STUDENT_LIST)
                print("Student deleted successfully.")
                return

        print("Student not found.")


class Admin:
    def __init__(self):
        self.student = Student()

    def access_dashboard(self):
        name = input("Enter the Admin name: ")
        password = input("Enter the admin password: ")

        if not self.student.viewdashboard(name, password):
            return

        option = int(input("Select a number between 1 & 5: "))

        if option == 1:
            self.student.viewStudents()
        elif option == 2:
            student_id = input("Enter student ID to search: ")
            self.student.searchStudent(student_id)
        elif option == 3:
            firstname = input("Enter Student firstname: ")
            lastname = input("Enter Student lastname: ")
            student_id = input("Enter Student ID: ")
            self.student.createStudent(firstname, lastname, student_id)
        elif option == 4:
            print("EDIT STUDENT DETAILS")
            student_id = input("Enter the student ID: ")
            self.student.editStudentDetails(name, password, student_id)
        elif option == 5:
            print("DELETE STUDENT")
            student_id = input("Enter the student ID to delete: ")
            self.student.deleteStudent(name, password, student_id)
        else:
            print("Invalid input. Input a number between 1 & 5")


if __name__ == "__main__":
    admin_panel = Admin()
    admin_panel.access_dashboard()