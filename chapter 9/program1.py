
f = open ("poem.txt.txt")
content = f.read()
if("bhaii " in content):
    print("the word present in content")

else:
    print("the word is not presnt in the content")

f.close()
