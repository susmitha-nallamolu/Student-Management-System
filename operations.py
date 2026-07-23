from student import Student
from utils import save_students, load_students

students = load_students()

START_ID = 1001


def generate_student_id():
    """
    Generate the next available student ID.
    """

    if not students:
        return START_ID

    return max(student.student_id for student in students) + 1


def add_student():
    """
    Add a new student.
    """

    while True:

        name = input("Enter Name: ").strip().title()

        if name.replace(" ", "").isalpha():
            break

        print("Invalid Name. Use only alphabets.")

    # Duplicate check
    for student in students:

        if student.name.lower() == name.lower():

            print("Student already exists.")
            return

    while True:

        try:

            age = int(input("Enter Age: "))

            if 18 <= age <= 60:
                break

            print("Age should be between 18 and 60.")

        except ValueError:

            print("Enter a valid number.")

    while True:

        course = input("Enter Course: ").strip().title()

        if course:
            break

        print("Course cannot be empty.")

    student = Student(
        generate_student_id(),
        name,
        age,
        course
    )

    students.append(student)

    save_students(students)

    print("Student Added Successfully!")


def view_students():

    """
    Display all students.
    """

    if not students:
        print("No Students Found.")
        return

    print("\n========== Student List ==========\n")

    for student in students:
        print(student)

    print()


def search_student():
    """
    Search student by ID.
    """

    try:

        student_id = int(input("Enter Student ID: "))

    except ValueError:

        print("Invalid ID.")
        return

    for student in students:

        if student.student_id == student_id:

            print("\nStudent Found\n")
            print(student)
            return

    print("Student Not Found.")


def update_student():
    """
    Update student details.
    """

    try:

        student_id = int(input("Enter Student ID: "))

    except ValueError:

        print("Invalid ID.")
        return

    for student in students:

        if student.student_id == student_id:

            print("\nCurrent Details")
            print(student)

            while True:

                try:

                    age = int(input("Enter New Age: "))

                    if 18 <= age <= 60:
                        break

                    print("Age should be between 18 and 60.")

                except ValueError:

                    print("Enter a valid number.")

            while True:

                course = input("Enter New Course: ").strip()

                if course:
                    break

                print("Course cannot be empty.")

            student.age = age
            student.course = course

            save_students(students)

            print("Student Updated Successfully!")

            return

    print("Student Not Found.")


def delete_student():
    """
    Delete student by ID.
    """

    try:

        student_id = int(input("Enter Student ID: "))

    except ValueError:

        print("Invalid ID.")
        return

    for student in students:

        if student.student_id == student_id:

            print("\nStudent Found")
            print(student)

            confirm = input("\nAre you sure? (Y/N): ").strip().upper()

            if confirm == "Y":

                students.remove(student)

                save_students(students)

                print("Student Deleted Successfully!")

            else:

                print("Delete Cancelled.")

            return

    print("Student Not Found.")