import json
import os
from datetime import datetime
from student import Student


class StudentManager:

    def __init__(self):
        self.students = []
        self.load_students()

    def load_students(self):
        if not os.path.exists("students.json"):
            with open("students.json", "w") as file:
                json.dump([], file)

        try:
            with open("students.json", "r") as file:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["roll_number"],
                        item["name"],
                        item["age"],
                        item["department"],
                        item["marks"]
                    )

                    self.students.append(student)

        except json.JSONDecodeError:
            print("Error: students.json contains invalid data.")
            self.students = []

        except Exception as e:
            print("Error loading student records:", e)

    def save_students(self):
        data = []

        for student in self.students:
            data.append(student.to_dict())

        try:
            with open("students.json", "w") as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            print("Error saving student records:", e)

    def add_student(self):
        print("\nAdd Student")

        roll = input("Enter Roll Number: ").strip()

        if roll == "":
            print("Roll Number cannot be empty.")
            return

        for student in self.students:
            if student.roll_number.lower() == roll.lower():
                print("A student with this Roll Number already exists.")
                return

        name = input("Enter Name: ").strip()

        if name == "":
            print("Name cannot be empty.")
            return

        try:
            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be greater than 0.")
                return

        except ValueError:
            print("Invalid age. Please enter a number.")
            return

        department = input("Enter Department: ").strip()

        if department == "":
            print("Department cannot be empty.")
            return

        try:
            marks = float(input("Enter Marks (0-100): "))

            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                return

        except ValueError:
            print("Invalid marks. Please enter a number.")
            return

        student = Student(
            roll,
            name,
            age,
            department,
            marks
        )

        self.students.append(student)

        self.save_students()

        print("Student added successfully.")

    def view_students(self):
        print("\nAll Student Records")

        if len(self.students) == 0:
            print("No student records found.")
            return

        for student in self.students:
            print("-" * 40)
            print("Roll Number:", student.roll_number)
            print("Name:", student.name)
            print("Age:", student.age)
            print("Department:", student.department)
            print("Marks:", student.marks)

        print("-" * 40)

    def search_student(self):
        print("\nSearch Student")

        roll = input("Enter Roll Number: ").strip()

        for student in self.students:

            if student.roll_number.lower() == roll.lower():

                print("\nStudent Found!")
                print("-" * 40)
                print("Roll Number:", student.roll_number)
                print("Name:", student.name)
                print("Age:", student.age)
                print("Department:", student.department)
                print("Marks:", student.marks)
                print("-" * 40)

                return

        print("Student not found.")

    # Update student information
    def update_student(self):
        print("\n Update Student")

        roll = input("Enter Roll Number: ").strip()

        for student in self.students:

            if student.roll_number.lower() == roll.lower():

                print("\nEnter new information.")
                print("Leave a field empty if you do not want to change it.")

                name = input(
                    "Enter Name [" + student.name + "]: "
                ).strip()

                if name != "":
                    student.name = name

                age = input(
                    "Enter Age [" + str(student.age) + "]: "
                ).strip()

                if age != "":
                    try:
                        age = int(age)

                        if age <= 0:
                            print("Age must be greater than 0.")
                            return

                        student.age = age

                    except ValueError:
                        print("Invalid age.")
                        return

                department = input(
                    "Enter Department [" + student.department + "]: "
                ).strip()

                if department != "":
                    student.department = department

                marks = input(
                    "Enter Marks [" + str(student.marks) + "]: "
                ).strip()

                if marks != "":
                    try:
                        marks = float(marks)

                        if marks < 0 or marks > 100:
                            print("Marks must be between 0 and 100.")
                            return

                        student.marks = marks

                    except ValueError:
                        print("Invalid marks.")
                        return

                self.save_students()

                print("Student updated successfully.")

                return

        print("Student not found.")

    def delete_student(self):
        print("\nDelete Student ")

        roll = input("Enter Roll Number: ").strip()

        for student in self.students:

            if student.roll_number.lower() == roll.lower():

                print("Student found:", student.name)

                confirm = input(
                    "Are you sure you want to delete this student? (y/n): "
                ).strip().lower()

                if confirm == "y":

                    self.students.remove(student)

                    self.save_students()

                    print("Student deleted successfully.")

                else:
                    print("Couldn't delete.")

                return

        print("Student not found.")

    # summary report
    def generate_report(self):
        print("\nGenerate Report")

        total_students = len(self.students)

        # students in each department
        departments = {}

        for student in self.students:

            if student.department in departments:
                departments[student.department] += 1
            else:
                departments[student.department] = 1

        # student with highest marks
        highest_student = None

        if len(self.students) > 0:

            highest_student = self.students[0]

            for student in self.students:

                if student.marks > highest_student.marks:
                    highest_student = student

        timestamp = datetime.now()

        try:

            with open("report.txt", "w") as file:

                file.write("STUDENT RECORD MANAGEMENT SYSTEM REPORT\n")


                file.write(
                    "Timestamp of Report Generation: "
                    + str(timestamp)
                    + "\n\n"
                )

                file.write(
                    "Total Number of Students: "
                    + str(total_students)
                    + "\n\n"
                )

                file.write(
                    "Students in Each Department:\n"
                )

                if len(departments) == 0:

                    file.write("No student records available.\n")

                else:

                    for department in departments:

                        file.write(
                            department
                            + ": "
                            + str(departments[department])
                            + "\n"
                        )

                file.write("\n")

                file.write("Student with Highest Marks:\n")

                if highest_student is None:

                    file.write(
                        "No student records available.\n"
                    )

                else:

                    file.write(
                        "Roll Number: "
                        + highest_student.roll_number
                        + "\n"
                    )

                    file.write(
                        "Name: "
                        + highest_student.name
                        + "\n"
                    )

                    file.write(
                        "Department: "
                        + highest_student.department
                        + "\n"
                    )

                    file.write(
                        "Marks: "
                        + str(highest_student.marks)
                        + "\n"
                    )

            print("Report generated successfully.")
            print("Report saved in report.txt.")

        except Exception as e:

            print("Error generating report:", e)

    # Sort students by marks
    def sort_by_marks(self):
        if len(self.students) == 0:
            print("No student records found.")
            return

        sorted_students = self.students.copy()

        for i in range(len(sorted_students)):

            for j in range(i + 1, len(sorted_students)):

                if sorted_students[i].marks < sorted_students[j].marks:

                    temp = sorted_students[i]

                    sorted_students[i] = sorted_students[j]

                    sorted_students[j] = temp

        print("\nStudents Sorted by Marks")

        for student in sorted_students:

            print(
                student.roll_number,
                "-",
                student.name,
                "-",
                student.marks
            )

     
    def top_three(self):

        if len(self.students) == 0:
            print("No student records found.")
            return

        sorted_students = self.students.copy()

        # Sort students by marks
        for i in range(len(sorted_students)):

            for j in range(i + 1, len(sorted_students)):

                if sorted_students[i].marks < sorted_students[j].marks:

                    temp = sorted_students[i]

                    sorted_students[i] = sorted_students[j]

                    sorted_students[j] = temp

        print("\n Top 3 Students")

        limit = 3

        if len(sorted_students) < 3:
            limit = len(sorted_students)

        for i in range(limit):

            student = sorted_students[i]

            print(
                str(i + 1)
                + ". "
                + student.name
                + " - "
                + str(student.marks)
                + " marks"
            )