class employee:
    company = "ITC"
    def show(self):
        print(f"the name is {self.name}and the salary is {self.salary}")




class programmer(employee):
    company = "ITC infotech"
    def showlanguage(self):
        print(f" the name is {self.name} and he is good with {self.language}language")




a = employee()
b = programmer()
print(a.company , b.company)