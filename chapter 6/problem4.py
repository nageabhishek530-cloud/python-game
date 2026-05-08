username = input("your username:")

if(len(username)<10):
    print("username contains less than 10 characters")
if(len(username)>=16):
    print("not valid")
else:
    print("all is good")