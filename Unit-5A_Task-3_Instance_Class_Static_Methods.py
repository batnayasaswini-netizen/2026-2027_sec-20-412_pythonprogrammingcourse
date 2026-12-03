class Student:
    college = "NRI University"

    def __init__(self, name):
        self.name = name

    def display(self):       # Instance method
        print("Name:", self.name)

    @classmethod
    def college_name(cls):   # Class method
        print("College:", cls.college)

    @staticmethod
    def message():           # Static method
        print("Welcome to Python")

s = Student("Ravi")

s.display()
Student.college_name()
Student.message()