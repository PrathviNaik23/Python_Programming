# n = int(input("enter :"))
# print(len(str(n)))

# n = int(input("enter number :"))
# count = 0
# while n>0:
#     count+=1
#     n//=10
# print(count)
# enter number :1216
# 4

# n = int(input("enter number :"))
# print(str(n)[::-1])
# enter number :123
# 321

# n = int(input("enter number :"))
# reverse = 0
# while n>0:
#     rem = n%10
#     reverse = reverse*10+rem
#     n//=10
# print(reverse)
# enter number :689
# 986

# n = int(input("enter number :"))
# sum = 0
# while n>0:
#     rem = n%10
#     sum +=rem
#     n//=10
# print(sum)
# enter number :678
# 21

# n = int(input("n :"))
# print(sum(list(map(int,list(str(n))))))
# n :123
# 6

# n = int(input("enter number :"))
# sum = 1
# while n>0:
#     if n ==0:
#         exit()
#     else:
#         rem = n%10
#         sum *=rem
#         n//=10
# print(sum)

# n = int(input("enter number"))
# even_count = 0
# odd_count = 0
# zero_count = 0
# while n>0:
#     m = n%10
#     if m == 0:
#         zero_count+=1
#     elif m%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
#     n//=10
# print(even_count,zero_count,odd_count)

# enter number108325
# 2 1 3

# l = [1,2,3,4]
# print(min(l))

# n = int(input("n: "))
# print(min(list(map(int,list(str(n))))))
# n: 9865473
# 3

# n = int(input("n: "))
# smallest = n%10
# while n>0:
#     if n%10<smallest:
#         smallest=n%10
#     n//=10
# print(smallest)
# n: 7654887
# 4

# greatest
# n = int(input("n: "))
# greatest = n%10
# while n>0:
#     if n%10>greatest:
#         greatest=n%10
#     n//=10
# print(greatest)
# n: 233585
# 8

# n = int(input("n: "))
# sum = 0
# temp = n
# len = len(str(temp))
# while temp>0:
#     m = temp%10
#     a = m**len
#     sum+=a
#     temp//=10
# print(sum)
# if sum == n:
#     print("amst number")
# else:
#     print("not amst number")
# n: 153
# 153
# amst number

# 1 to n
# n = int(input("n: "))
# for i in range(1,n+1):
#     sum = 0
#     temp = i
#     l = len(str(i))
#     while temp>0:
#         m = temp%10
#         a = m**l
#         sum+=a
#         temp//=10
#     if sum == i:
#         print(i,end=' ')

# n: 200
# 1 2 3 4 5 6 7 8 9 153

# n = int(input("n: "))
# count = 0
# i = 1
# while count!=n:
#     sum = 0
#     temp = i
#     l = len(str(i))
#     while temp>0:
#         m = temp%10
#         a = m**l
#         sum+=a
#         temp//=10    
#     if sum == i:
#         print(i,end=' ') 
#         count+=1
#     i+=1      
# n: 20
# 1 2 3 4 5 6 7 8 9 153 370 371 407 1634 8208 9474 54748 92727 93084 548834 

# n = int(input("n: "))
# sum = 0
# temp = n
# while temp>0:
#     b=1
#     m = temp%10
#     for i in range(1,m+1):
#         b*=i
#     sum+=b
#     temp//=10
# if sum == n:
#     print(f"{n} is strong number")
# else:
#     print(f"{n} is not strong number")


# n = int(input("enter number :"))
# reverse = 0
# temp = n
# while temp>0:
#     rem = temp%10
#     reverse = reverse*10+rem
#     temp//=10
# if reverse == n:
#     print("palindrom number")
# else:
    # print("not palindrom number")    
# enter number :121
# palindrom number    

# n = int(input("enter number :"))
# sum = 0
# for i in range(1,n//2+1):
#     if n%i==0:
#         sum+=i
# if sum==n:
#     print(f'{n} is a perfect number')        
# else:
#     print(f"{n} is not a perfect number")
# enter number :28
# 28 is a perfect number

# n = int(input("enter number :"))
# sum = 0
# product = 1
# while n>0:
#     sum+=n%10
#     product*=n%10
#     n//=10
# if sum==product:
#     print(f'a spy number')        
# else:
#     print(f"not a spy number")
# enter number :1124
# a spy number    

# n = int(input("enter number :"))
# sum = 0
# temp = n
# while temp>0:
#     sum+=temp%10
#     temp//=10
# if n%sum==0:
#     print(f'a harshads number')        
# else:
#     print(f"not a harshads number")

# enter number :18
# a hurshads number

# n = int(input("enter number :"))
# sum = 0
# temp = n**2
# while temp>0:
#     sum+=temp%10
#     temp//=10
# if sum==n:
#     print(f'a neon number')        
# else:
#     print(f"not a neon number")
# enter number :9
# a neon number    

# n = int(input("enter number :"))
# sum = 0
# temp = n
# p = len(str(n))
# while temp>0:
#     sum+=(temp%10)**p
#     temp//=10
#     p-=1
# if sum==n:
#     print(f'a disarium number')        
# else:
#     print(f"not a disarium number")
# enter number :135
# a disarium number    

# n = int(input("enter number :"))

# if str(n**2).endswith(str(n)):
#     print(f'a auto morphic number')        
# else:
#     print(f"not automorphic number")
# enter number :25
# a auto morphic number    

# n = int(input("enter number :"))
# while n!=1 and n!=4:
#     total = 0

#     while n>0:
#         digit = n%10
#         total+=digit**2
#         n//=10
#     n=total
# if n==1:
#     print("happy number")   
# else:
#     print("not happy number")  
# enter number :19
# happy number          
# ------------OR--------------

# n = int(input('n: '))
# sum=0
# while len(str(n))>1:
#     sum = 0
#     while n>0:
#         sum+=(n%10)**2
#         n//=10
#     n=sum
# if n==1:
#     print("happy number")
# else:
#     print("not happy number")            

# Decimal to Binary
# def decimal_to_binary():
    # n = int(input("n: "))
    # bin = 0
    # p = 1
    # while n>0:
    #     bin+=(n%2)*p
    #     n//=2
    #     p*=10
    # print(bin)

# decimal_to_binary()    
# n: 10
# 101

# binary to decimal
# n = int(input("n: "))
# decimal = 0
# bit_val = 1
# while n>0:
#     rem = n%10
#     decimal+=rem*bit_val
#     n//=10
#     bit_val*=2
# print(decimal)
# n: 1010
# 10

# n = int(input("n: "))
# octal = 0
# p = 1
# while n>0:
#     octal+=(n%8)*p
#     n//=8
#     p*=10
# print(octal)
# n: 65
# 101

# decimal to hexa decimal
# n = int(input("n: "))
# hex = ""
# hex_val = "0123456789ABCDEF"
# while n>0:
#     rem = n%16
#     hex = hex_val[rem]+hex
#     n//=16
# print(hex)
# n: 1999
# 7CF

# hexadecimal to decimal
n = (input("n: "))
hex_val = "0123456789ABCDEF"
while n>0:
    rem = n%16
    hex = hex_val[rem]+hex
    n//=16
print(hex)