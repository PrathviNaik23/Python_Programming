# n = int(input("enter n: "))
# for i in range(n):
#     for j in range(n):
#         if i==0 or j==0 or i==n-1 or j==n-1 or i==n//2 or j==n//2:
#             print("*",end=' ')
#         else:
#             print(' ',end=' ')
#     print() 
# 
# n = int(input("enter n: "))
# for i in range(n):
#     val = n
#     for j in range(n):
#         if i+j<=n-1:
#             print(val,end=' ')
#             val-=1
#         else:
#             print(' ',end=' ')
#     print()              

# n = int(input("enter n: "))
# val = 1
# spc = n-1
# for i in range(n):
#     for j in range(spc):
#         print(' ',end=' ')
#     for k in range(val):
#         print('*',end=' ')
#     print()  
#     val+=2
#     spc-=1

# n = int(input("enter n: "))
# for i in range(n):
#     for j in range(i):
#         print(' ',end=' ')
#     for k in range(2*(n-i)-1):
#         print('*',end=' ')
#     print()  

n = int(input("n: "))
for i in range(1,n+1):
    print('* '*i)
    