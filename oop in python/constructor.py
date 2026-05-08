# All classes have a function called _init_(),which is always executed when the object is being initiated.
#Also known as _init_function
# Initiates when new objects is created.

class student:

    #default constructors
    def __init__(self):
        pass

    #parameterized constructor
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("adding new students in databases.")

s1 = student("Abhii",99)
print(s1.name,s1.marks)
s2 = student("Raj",98)
print(s2.name,s2.marks)