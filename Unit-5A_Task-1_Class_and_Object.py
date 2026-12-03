class Student:
    name = "Rahul"
    age = 20

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Creating an object
s1 = Student()

# Accessing attributes
print("Student Details:")
print(s1.name)
print(s1.age)

# Accessing method
s1.display()