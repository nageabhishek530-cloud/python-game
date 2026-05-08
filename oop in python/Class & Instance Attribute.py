# Instance attribute means different for all object , eg, every student has difeerent marks , name etc.
# it represted by self.

# class attribute means common ,eg, every student has same college name 
# object atribute > class atribute


class student:
    college_name = "IIT bombay"
    name = "anonymous" # class attribute  
    def __init__(self):
        pass

    
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("adding new students in databases.")

s1 = student("Abhii",99)
print(s1.name,s1.marks)
s2 = student("Raj",98)
print(s2.name,s2.marks)

print(s1.college_name)