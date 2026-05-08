

word = "donkey"
with open("chapter 9/Ffile.txt","r") as f:
    content = f.read()

contentNew = content.replace(word,"######")


with open("chapter 9/Ffile.txt ","w") as f:
    f.write(contentNew) 