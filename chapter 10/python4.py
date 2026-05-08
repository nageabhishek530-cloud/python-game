

from random import randint 
class Train:

    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self,trainNo,fro,to):
        print(f"Ticket is bookeed in train no: {trainNo}from {fro} to {to}")

    def getStatus(self,trainNo):
        print(f"Train no: {trainNo} is running on time")

    def getFare(self,trainNo,fro,to):
        print(f"Ticket fare in train no: {trainNo} from {fro} to {to} is {randint(222,5555)}")






t = Train(12399)
t.book("Rampur" , "Delhi")
t.getStatus()
t.getFare("Rampur" , "Delhi")