letter = ''' Dear <|name|>,
         you are selected!
         <|Date|> '''
print(letter.replace("<|name|>", "abhii").replace("<|Date|>","10 may 2030"))


letter = ''' Dear name,
         you are selected!
         Date '''
print(letter.replace("name", "abhii").replace("Date","10 may 2030"))
