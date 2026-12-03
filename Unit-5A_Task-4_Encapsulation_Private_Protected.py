class Student:
    def __init__(self):
        self._name = "Ravi"       # Protected attribute
        self.__marks = 90         # Private attribute

    def display(self):
        print("Name:", self._name)
        print("Marks:", self.__marks)

s = Student()
s.display()