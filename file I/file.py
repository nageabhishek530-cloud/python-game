
# reading a file 
f = open("myfile.txt","r")
data = f.read()
print(data)
print(type(data))
f.close()

# writing file 

# w - dellete old data and ad new data 
# a - append data to old data 

f = open("myfile.txt","a")
data = f.write(" \n but not understanad how to learn")
print(data)
f.close()

# create a file 
f = open("sample.txt","w")
data = f.write("\n abhii is good until u mess with him")
print(data)
f.close()


# for reading and writing file - but its not  truncate :

f = open("sample.txt","r+")
data = f.write("raj")
print(data)
f.close()

# for reading and writing file - but its  truncate :
f = open("sample.txt ","w+")
print(f.read())
f.close()

 # for reading and writing file - append
f = open("sample.txt","a+")
print(f.read())
print(f.write("abhi is trying to learn multiple things at a same time "))
f.close()