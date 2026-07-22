class Student:
    def __init__(self, roll_number, name, age, department, marks):
        self.roll_number = roll_number
        self.name = name
        self.age = age
        self.department = department
        self.marks = marks

    def to_dict(self):
        student_data = {
            "roll_number": self.roll_number,
            "name": self.name,
            "age": self.age,
            "department": self.department,
            "marks": self.marks
        }

        return student_data