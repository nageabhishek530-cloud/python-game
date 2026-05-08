

class employee:
 name = "abhii"
 language = "python"
 salary = 1250




harry = employee()
print(harry.name, harry.language)



#second code


class employee:
 language = "python"
 salary = 1250

dev = employee()
print(dev.salary, dev.language)



# instance vs class attributes


class employee:
 language = "python"
 salary = 1250

dev = employee()
dev.language = "javascript"
print(dev.salary, dev.language)



#self paramter 

class employee:
 language = "python"
 salary = 1250

 def getInfo(self):
  print(f"The language is {self.language}. The salary is {self.salary}")

dev = employee()
dev.language = "javascript"
employee.getInfo(dev)
