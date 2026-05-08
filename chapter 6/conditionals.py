a = int(input("enter your age:"))
if (a > 18):
    print(" you are above the age")
    print("good for you")

elif(a < 0):
    print("you are entering invalid age")     

else: 
    print("you are below the age")  

print("end of the program")


#program 2

a = (int(input("enter your marks:"))) 
if (a>=90):
    print("A grade")

elif (a >=80):
    print("B grade")

elif (a >= 70):
    print(" C grade")

elif (a >= 60):
    print(" D grade")

elif (a >= 50):
    print("E grade")

else :
    print("fail")


# program 3 

a = int(input("enter your age:"))

if (a%2 == 0):
    print("a is even")

if (a > 18):
    print(" you are above the age")
    print("good for you")

elif(a < 0):
    print("you are entering invalid age")     

else: 
    print("you are below the age")  

print("end of the program")





is_hot = False

if is_hot :
    print("hot abhii today")

else:
    print("dont worry ")





price = 10000 
has_good = False 
if has_good :
    payment = 0.99 * price 
else:
    payment = 0.55 * price 
print (f"payment:{payment}")




has_high_income = True
has_good_credit = True

if has_high_income and has_good_credit:
    print("eligible for loan:")
else:

    print(" not eligible for loan:")