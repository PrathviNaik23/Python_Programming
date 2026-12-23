# even number
# n = int(input('n :'))
# for i in range(2,2*n+1,2):
#     print(i,end=' ')

# n = int(input('n :'))
# for i in range(1,2*n+1,2):
#     print(i,end=' ')
# n :5
# 1 3 5 7 9 %      

# square root
# ni**2,end=' ')
# n :4 = int(input('n :'))
# for i in range(1,n+1):
#     print(
# 1 4 9 16 %     

# cube
# n = int(input('n :'))
# for i in range(1,n+1):
#     print(i**3,end=' ')

# reverse even number
# n = int(input('n :'))
# for i in range(2*n,1,-2):
#     print(i,end=' ')
# n :4
# 8 6 4 2 %     

# reverse odd seriese
# n = int(input('n :'))
# for i in range(2*n-1,0,-2):
#     print(i,end=' ')
# n :4
# 7 5 3 1     

# even and odd mix
# n = int(input('n :'))
# odd,even = 1,2
# for i in range(n):
#     if i%2==0:
#         print(even,end=' ')
#         even+=2
#     else:
#         print(odd,end=' ') 
#         odd+=2   
# n :4
# 2 1 4 3 %       
# 
# optimized way 
# n = int(input('n :'))
# for i in range(n):
#     if i%2==0:
#         print(i+2,end=' ')
#     else:
#         print(i,end=' ')

# n = int(input('n :'))
# a,b = 0,1
# for i in range(n):
#     print(a,end=' ')
#     c = a+b
#     a = b 
#     b = c

# sum of n number
# n = int(input("enter number :"))
# sum = 0
# for i in range(1,n+1):
#     sum+=i
# print(sum)   
# enter number :5
# 15  

# sum of even number
# n = int(input("enter number :"))
# sum = 0
# for i in range(1,n+1):
#     if i%2==0:
#         sum+=i
# print(sum)
# enter number :10
# 30

# sum of odd number
# n = int(input("enter number :"))
# sum = 0
# for i in range(1,n+1):
#     if i%2!=0:
#         sum+=i
# print(sum)
# enter number :10
# 25

# n = int(input("enter number :"))
# sum = 0
# for i in range(1,n+1):
#     sum+=i**2
# print(sum)
# enter number :5
# 55

# print sum n odd number
# n = int(input("n :"))
# print(n**2)
# n :5
# 25

# n = int(input("n :"))
# res = 1
# for i in range(1,n+1):
#     res*=i
# print(res)    
# n :5
# 120

# n = int(input("n :"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i,end=' ')
# n :10
# 1 2 5 10 %       

# n = int(input("n :"))
# for i in range(1,n//2+1):
#     if n%i==0:
#         print(i,end=' ') 
# print(n)         
# n :10
# 1 2 5 10

# n = int(input("n :"))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# print(count)         
# n :10
# 4

# it is optimized code less time complexity
# n = int(input("n :"))
# count = 0
# loop_count = 0
# for i in range(2,n//2+1):
#     loop_count+=1
#     if n%i==0:
#         count+=1
#         break
# if count == 0:
#     print("Prime Number")
# else:
#     print("not prime number")    
# print(loop_count)    
# n :100
# not prime number
# 1

# n = int(input("n :"))
# for i in range(2,n+1):
#     prime = True

#     for j in range(2,i):
#         if i%j==0:
#             prime=False
#             break

#     if prime:
#         print(i,end=' ')    
# n :10
# 2 3 5 7 %                 

# differnt logic
# n = int(input("n :"))
# for i in range(2,n+1):
#     count = 0

#     for j in range(2,i//2+1):
#         if i%j==0:
#             count+=1
#             break

#     if count==0:
#         print(i,end=' ')    
# n :10
# 2 3 5 7 %                                                                                

n = int(input("n: "))
prime_count = 0
i = 2
while prime_count != n:
    count = 0
    for j in range(2,i//2+1):
        if i%j==0:
            count+=1
            break

    if count==0:
        print(i,end=' ')
        prime_count+=1
    i+=1
# n: 5
# 2 3 5 7 11 %     