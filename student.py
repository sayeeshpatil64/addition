# Student Details Management Program in Python

class Student:
    def __init__(self, roll_no, name, age, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        """Display student details."""
        print(f"Roll No: {self.roll_no}")
        print(f"Name   : {self.name}")
        print(f"Age    : {self.age}")
        print(f"Marks  : {self.marks}")


