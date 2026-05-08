s = set()
n = input("Enter number: ")
s.add(int(n))

n = input("Enter number: ")
s.add(int(n))
n = input("Enter number: ")
s.add(str(n))
n = input("Enter number: ")
s.add(str(n))
print(s) 


# method 2 

s = set()
s.add(18)
s.add("18")
print(s)