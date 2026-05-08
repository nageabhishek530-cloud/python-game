
# # Check if number is even or odd
# n = int(input("enter a number :"))
# if n%2==0:
#     print("even")
# else:
#     print("odd")


# # # Find largest of 3 numbers
# n1= int(input("enter a number:"))
# n2 = int(input("enter a number:"))
# n3 = int(input("enter a number:"))
# if (n1>=n2 and n1>=n3):
#     print("n1 is largest number",n1)
# elif(n2>=n3 and n2>=n1):
#     print("n2 is largest number",n2)
# else:
#     print("n3 is largest number",n3)

# # #fibonaciii number
# n = int(input("enter a number :"))
# a =0
# b = 1
# for i in range(n):
#     print(a)
#     c = a+b
#     a = b 
#     b = c


# # Sum of digits
# n = int(input("enter a number:"))
# total = 0 
# while n>0:
#     total+=n%10
#     n= n//10
# print(total)



# # Reverse a number
# n = int(input("enter a number:"))
# rev =0
# while n >0:
#     last_digit = n %10
#     rev = rev*10 +last_digit
#     n = n//10
# print(rev)


# # # Factorial of a number
# n = int(input("enter a number :"))
# fact = 1
# for i in range(1, n+1):
#     fact*=i
# print(fact)


# #Check prime number
# n = int(input("enter a number:"))
# if n<=1:
#     print("Not Prime ")
# else:
#     for i in range(2,n):
#         if n %i ==0:
#             print(" Not Prime")
#             break;
#     else:
#         print("Prime")
 
# #Fibonacci series (n terms)
# n = int (input("enter a numvber:"))
# a = 0 
# b =1
# for i in range(n):
#     print(a)
#     c =a+b
#     a = b
#     b=c

# # count a digit
# n = int(input("enter a  num:"))
# count = 0
# while n >0:
#     n = n//10 
#     count+=1
# print(count)

# Palindrome Number
#n = int(input("enter a number:"))
# rev =0
# original = n
# while n >0:
#     last_digit = n%10
#     rev= rev*10+last_digit
#     n=n//10
# if original == rev:
#     print("palindrome")
# else:
#     print("Not Palindrome")


# Swap two numbers
# a = int(input("enter a number a :"))
# b = int(input("enter a number b:"))
# temp =a 
# a = b 
# b = temp 
# print("after swap")
# print("a=",a)
# print("b=",b)


# Count vowels in string
# str = "abhsihe shek skemii ennnhce e meknfjjfkjnena akkejhfhnfuhmnjffkjhfnkeej nuajdnfkjde"
# count=0
# for ch in str:
#     if ch in"aeiou":
#       count+=1
# print("count=",count)


# # Reverse a string
# n = "abhi is trying to learn gen ai "
# print(n[::-1])


# # Find length of string .
# n = "abhi is trying to learn gen ai"
# print(len(n))



# Find length of string without len()   
# n = "abhi is trying to learn gen ai"
# count = 0
# for ch in n:
#     count += 1
# print(count)


# # Check palindrome string
# str = "tis a sit"
# rev = str[::-1]
# if rev == str:
#     print("Palindrome")
# else:
#     print("Not Palindrome")



##Remove duplicates from list
# list =[1,1,1,2,2,3,4,5,5,6,6,3,2,1,4,5,6,7,8,9,]
# new_list = []
# for item in list:
#     if item not in new_list:
#         new_list.append(item)
# print(new_list)





# #Find second largest number
# n1 = int(input("enter a n1:"))
# n2 = int(input("enter a n2:"))
# n3 = int(input("enter a n3:"))
# if (n1 >= n2 and n1<=n3) or (n1 <= n2 and n1>=n3):
#     print("n1 is second larget number")
# elif (n2 >= n1 and n2<=n3) or (n2 <= n1 and n2>=n3):
#     print("n2 is second larget number")
# else:
#     print("n3 is second largest number ")



# Count frequency of elements
# list= [1,2,3,3,4,4,4]
# freq ={}
# for item in list:
#     if item in freq:
#         freq[item]+=1    
#     else:
#         freq[item]=1
# print(freq)




# # Find common elements in two lists
# l1 = [ 1,1,2,3,4,5,5,6,6,66,6,2,3,4,5,7,8,9,0,0]
# l2=[1,8,8,9,9,8,7,56,4,3,1,5,8,5,88,2,8,9,2,5,962]
# l3 = []
# for item in l1:
#     if item in l2 and item not in l3:
#         l3.append(item)
# print(l3)




# # Merge two lists
# s1= [ 1,1,2,3,4,5,5,6,6,66,6,2,3,4,5,7,8,9,0,0]
# s2=[1,8,8,9,9,8,7,56,4,3,1,5,8,5,88,2,8,9,2,5,962]
# s3 = s1+s2
# print(s3)


# # Sum of list elements
# s1= [ 1,1,2,3,4,5,5,6,6,66,6,2,3,4,5,7,8,9,0,0]
# print(sum(s1))


# # Sum of list elements
# s1= [ 1,1,2,3,4,5,5,6,6,66,6,2,3,4,5,7,8,9,0,0]
# total = 0 
# for i in s1:
#     total+=i
# print(total)



# # Find smallest element
# l1 = [ 1,2,3,4,9,5,6,7,8,8,2,3,4,]
# min_val =l1[0]
# for item in l1:
#     if item <min_val:
#         min_val = item

# print(min_val)








# projects :

# import sqlite3

# # Create/connect to database
# conn = sqlite3.connect("employee.db")
# cursor = conn.cursor()

# # Create table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS employees (
#     id INTEGER PRIMARY KEY,
#     name TEXT,
#     department TEXT,
#     salary REAL
# )
# """)

# # Insert data
# employees_data = [
#     (1, "Alice", "HR", 50000),
#     (2, "Bob", "IT", 70000),
#     (3, "Charlie", "IT", 80000),
#     (4, "David", "Finance", 60000),
#     (5, "Eva", "HR", 55000)
# ]

# cursor.executemany("INSERT OR REPLACE INTO employees VALUES (?, ?, ?, ?)", employees_data)

# conn.commit()


# cursor.execute("SELECT AVG(salary) FROM employees")
# avg_salary = cursor.fetchone()[0]
# print("Average Salary:", avg_salary)

# cursor.execute("SELECT MAX(salary) FROM employees")
# max_salary = cursor.fetchone()[0]
# print("Highest Salary:", max_salary)

