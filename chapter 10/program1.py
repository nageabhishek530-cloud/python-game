class programmer:
    company = "Microsoft"
    def __init__(self, name, salary,pin):
        self.name = name
        self.salary = salary 
        self.pin = pin


p = programmer("harry", 120000,431105)
print(p.name,p.salary,p.pin,p.company)
p = programmer("abhii", 240000,221105)
print(p.name,p.salary,p.pin,p.company)
