


class Calculator:
    def __init__(self, n):
        self.n = n 

    def square(self):
        print(f"the square is {self.n*self.n}")


    def square_root(self):
        print(f"the square_root is {self.n**1/2}")
    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")


    def greet(self):
        print("hello ! good morning")
       

    @staticmethod # by static method  
    def hello():
        print("hello there!")





a = Calculator(4)
a.hello()
a.square()
a.cube()
a.square_root()
a.greet()