# n = int(input("n: "))
# for i in range(n):
#     for j in range(n):
#         print('*',end=' ')
#     print()    

# n = int(input("n: "))
# for i in range(1,n+1):
#     print('*'*i)


# n = int(input("n: "))
# for i in range(n,0,-1):
#     print('*'*i)

# n = int(input("n: "))
# for i in range(n):
#     for j in range(n):
#         if i<=j:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')    
#     print()

# n = int(input("n: "))
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=' ')
#     for k in range(2*i+1):  
#         print('*',end=' ') 
#     print()  

# n = int(input("n: "))
# for i in range(n):
#     for j in range(i):
#         print(" ",end=' ')
#     for k in range(2*(n-i)-1):  
#         print('*',end=' ') 
#     print()      

# n = int(input("n: "))
# for i in range(n-1,-n,-1):
#     for j in range(abs(i)):
#         print(" ",end=' ')
#     for k in range(2*(n-abs(i))-1):  
#         print('*',end=' ') 
#     print()  

# n = int(input('n: '))
# for i in range(n):
#     for j in range(n):
#         if i==0 or j==0 or i==n-1 or j==n-1:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()         

# n = int(input('n: '))
# val = 1
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(val,end=' ')
#         else:
#             print(' ',end=' ')

#     print() 
#     val+=1

# n = int(input('n: '))
# for i in range(n):
#     val = 1
#     for j in range(n):
#         if i+j<=n-1:
#             print(val,end=' ')
#             val+=1
#         else:
#             print(' ',end=' ')

#     print()   

n = int(input('n: '))
val = 1
for i in range(n):
    for j in range(n):
        if i>=j:
            print(val,end=' ')
            val+=1
        else:
            print(' ',end=' ')

    print()