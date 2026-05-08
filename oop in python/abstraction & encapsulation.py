
# Abstraction - hiding & implementations detail of class and only showing the essential features to the user.

class car:
    def __init__(self):

        self.acc = False
        self.brake = False
        self.clutch = False

    def start(self):

        self.cluth = True
        self.acc = True
        print("car started..")



car1 = car()
car1.start()



# Encapsulation -wrapping data and functions into a single unit(object).


#program 1 


class Account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc
    
    

acc1 = Account(10000,12345)
print(acc1.balance)
print(acc1.account_no)

