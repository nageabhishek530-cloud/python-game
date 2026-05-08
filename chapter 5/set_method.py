
s = {1,5,32,54,5,5,5,"harry"}

print(s,type(s))
#s.add(566)
s.remove(1)
#s.clear()
print(s)


s1 = {1,2,3}
s2= {4,2,3,5,6}
print(s1.union(s2))
print(s1.intersection(s2))
print({1,2}.issubset(s1))