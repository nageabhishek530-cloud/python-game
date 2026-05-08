n = int(input("enter the number:"))
for i in range(1, n+1):
    print(" "*(n - i), end="" )
    print("*"*(2*i-1), end="")
    print("")





    # problem 8 


n = int(input("enter the number:"))
for i in range(1, n+1):
    print(" "*(n - i), end="" )
    print("*"*i, end="")
    print("")


# program 9


n = int(input("enter the number:"))
for i in range(1, n+1):
    if (i==1 or i ==n,):
        print("*"*n,end="")
    else:
        print("*",end="")
        print(" "*(n-2),end="")
        print("*", end="")
        print("")



# program 10


n = int(input("enter number:"))
for i in range(1,11):
    print(f"{n}X{11-i} = {n*(11-i)}")