#Print numbers from 1 to 50
# for i in range(1,51):
#     print(i)


#Print even numbers from 1 to 100
# for i in range(1,101):
#     if i%2==0:
#         print(i)


#   Take a number and print its multiplication table

#n = int(input("enter a number:"))
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")


# Find sum of first N numbers 
# n = int(input("enter a number:"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print("sum",sum)





# Count digits in a number
# n = int(input("Enter a number: "))
# count = 0
# while n > 0:
#     n = n // 10
#     count += 1

# print("Digits:", count)


# Reverse a number (e.g., 123 → 321)
# n = int(input("enter a number: "))
# rev = 0
# while n >0:
#     last_digit = n%10
#     rev = rev*10 +last_digit
#     n =n//10
# print(rev)


 #Check if number is palindrome
# n = int(input("enter a number:"))
# rev=0
# original =n
# while n >0:
#     last_digit = n%10
#     rev = rev*10+last_digit
#     n =n//10
# if original ==rev:
#         print("n is palidrome")
        
# else:
#         print("n is not palidrome")



# Find largest of 3 numbers
# n1 = int(input("enter a number1:"))
# n2 = int(input("enter a number2:"))
# n3 = int(input("enter a number3:"))

# if n1>=n2 and n1>=n3:
#     print("n1 is greater",n1)
# elif n2>=n3 and n2>=n1:
#     print("n2 is greater ",n2)

# else:
#     print("n3 is greater ",n3)







# Check if number is prime
# n = int(input("enter a number:"))
# if n<=1:
#     print("Not Prime")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             print("Not Prime")
#             break;
#     else:
#         print(" Prime")



# # # Print Fibonacci series up to N
# N = int(input("enter a number:"))
# a = 0 
# b = 1
# for i in range(N):
#      print(a)
#      c = a + b 
#      a = b 
#      b = c

 

# # Factorial of a number
# n = int(input("enter a number:"))
# fact = 1
# for i in range(1,n+1):
#     fact*=i
# print(fact)


# # Count vowels in a string
# str = " abhi is  good boy until you him doing wrong "
# count=0
# for ch in str:
#     if ch in "aeiou":
#         count+=1
# print("count", count)



# # Check if two strings are anagrams
# s1= input("enter a str1:")
# s2 = input("enter a str2:")
# if sorted(s1)==sorted(s2):
#     print("anagram")
# else:
#     print("not anagram")




# function practice:


# def check_even_odd(num):
    
#     if num%2 ==0:
#         return("even")
#     else:
#         return("odd")
# print(check_even_odd(5))


# Function to find the square of a number
# def check_square(num):
#     return num*num
# print(check_square(10))
# print(check_square(5))
    
# Function to return the largest of two numbers
# def largest_number(num1,num2,num3):
#     if num1>=num2 and num1>=num3:
#         return num1
#     elif num2 >=num3 and num2>=num1:
#         return num2
#     else:
#         return num3
# print(largest_number(1,2,3))

# # Function to calculate factorial
# def factorial(n):  
#     n = int(input("enter a number:"))
#     fact = 1
#     for i in range(1,n+1):
#        fact*=i
#     print(fact)
# factorial(5)

# # Function to check prime number
# def prime(n): 
#   if n<=1:
#     return "Not Prime"
#   for i in range(2,n):
#     if n%i==0:
#       return "Not Prime"
#   return "Prime"

# num = int(input("enter a number:"))
# print(prime(num))


# Function to reverse a number
# def check_reverse(n):
#     rev = 0
#     while n >0:
#         last_digit = n%10
#         rev = rev*10+last_digit
#         n =n//10
#     return rev
# num = int(input("Enter a number: "))
# print(check_reverse(num))




# Function to check palindrome
# def check_Palindrome(n):
#     if n <0:
#         return "Not Palindrome"
#     rev =0
#     original =n
#     while n>0:
#         last_digit = n%10
#         rev=rev*10+last_digit
#         n=n//10
#     if original==rev:
#         return "Palindrome"
#     else:
#         return "Not Palindrome"

# num =int(input("enter a number:"))
# print(check_Palindrome(num))


#Function to find sum of digits
# def check_sum(n):
#     total =0
#     while n>0:
#         total+=n%10
#         n=n//10
#     return total
# num =(int(input("enter a number:")))
# print(check_sum(num))

# # Function to find all prime numbers in a range
# def Prime(n):
#     if n<=1:
#         return"Not Prime"
#     for i in range(2,n):
#         if n%i==0:
#             return "Not Prime"
#     return "Prime" 
# n = int(input("enter a number:"))
# print(Prime(n))


# # Function to check anagram
# def anagram(s1,s2):
#     s1= input("enter a str1:")
#     s2 = input("enter a str2:")
#     if sorted(s1)==sorted(s2):
#         print("anagram")
#     else:
#         print("not anagram")
# anagram("s1" ,"s2")


# Function to return Fibonacci series up to n terms
# def fibonacii(n):
#     a = 0
#     b = 1
#     for i in range(n):
#         print(a)
#         c = a+b
#         a=b
#         b=c
# fibonacii(5)


#Function to find sum of digits
# def check_sum(n):
#     total =0
#     while n>0:
#         total+=n%10
#         n=n//10
#     return total
# num =(int(input("enter a number:")))
# print(check_sum(num))



# # rev number :
# def rev(n):
#     rev = 0 
#     while n >0:
#         last_digit = n %10
#         rev = rev*10 +last_digit
#         n = n //10
#     return rev
# num = int(input("enter a number :"))
# print(rev(num))

# Function to reverse a number
# def check_reverse(n):
#     rev = 0
#     while n >0:
#         last_digit = n%10
#         rev = rev*10+last_digit
#         n =n//10
#     return rev
# num = int(input("Enter a number: "))
# print(check_reverse(num))

# Function to find second largest number in a list
# Function to count vowels in a string
# Function to remove duplicates from list
# Function to count frequency of each element in list
# Function to sort a list without using sort()
# Function to merge two lists and remove duplicates
# Function to check Armstrong number
# Function to find GCD of two numbers
