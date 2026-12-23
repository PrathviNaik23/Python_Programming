# Recursion | 
# def fun(n):
#     if n<4:
#         print(n,end=' ')
#         fun(n+1)

#     print(n,end=' ')    
# print("Start")    
# fun(0)    
# print("\nStop")
# Start
# 0 1 2 3 4 3 2 1 0 
# Stop

# display 1 to n using recursion
# def display(n):
#     if n!=1:
#         display(n-1)
#     print(n,end=' ')

# n = int(input("n: "))
# display(n)
# n: 10
# 1 2 3 4 5 6 7 8 9 10 %  

# reverse
# def display(n):
#     print(n,end=' ')
#     if n!=1:
#         display(n-1)
    

# n = int(input("n: "))
# display(n)
# n: 10
# 10 9 8 7 6 5 4 3 2 1 % 

# factorial using recursion
# def fact(n):
#     if n==0:
#         return 1

#     return n*fact(n-1)
    

# n = int(input("n: "))
# print(fact(n))
# n: 5
# 120

# sum of n using Recursion
# def sum(n):
#     if n==0:
#         return 0

#     return n+sum(n-1)
    

# n = int(input("n: "))
# print(sum(n))
# n: 5
# 15

# number of digit
# def Count(n):
#     if n<10:
#         return 1
#     return 1+Count(n//10)

# n = int(input("n: "))
# print(Count(n))
# n: 17658
# 5

# sum of numbers
# def sum_digit(n):
#     if n==0:
#         return 0
#     return n%10 + sum_digit(n//10)

# n = int(input("n: "))
# print(sum_digit(n))

# n: 10847
# 20

# product of numbers
# def sum_digit(n):
#     if n==0:
#         return 1
#     return n%10 * sum_digit(n//10)

# n = int(input("n: "))
# print(sum_digit(n))
# n: 1234
# 24

# def GCD(a,b):
#     if b==0:
#         return a
#     return GCD(b,a%b)

# print(GCD(12,8))
# 4

# def fun1(n):
#     if n>0:
#         print(n,end=' ')
#         fun1(n+1)
# fun1(1)       
# RecursionError: maximum recursion depth exceeded 

import sys
print(sys.getrecursionlimit())