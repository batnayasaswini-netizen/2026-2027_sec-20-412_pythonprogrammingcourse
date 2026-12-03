# Multiple Inheritance
class Father:
    def father(self):
        print("Father: Hardworking")

class Mother:
    def mother(self):
        print("Mother: Caring")

class Child(Father, Mother):
    def child(self):
        print("Child: Learning")

# Multilevel Inheritance
class A:
    def display(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(B):
    def print_msg(self):
        print("Class C")

obj = Child()
obj.father()
obj.mother()
obj.child()

obj2 = C()
obj2.display()
obj2.show()
obj2.print_msg()