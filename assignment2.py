# n = int(input("n :"))
# spc = n-1
# str = 1
# val = 1
# for i in range(n):
#     for j in range(spc):
#         print(' ',end=' ')
#     for k in range(str):
#         print(val,end=' ')
       
#     print()
#     spc-=1
#     str+=2 
#     val+=1
    # if val>9:val=1   
# n :4
#       1 
#     2 2 2 
#   3 3 3 3 3 
# 4 4 4 4 4 4 4    

# n = int(input("n :"))
# spc = n-1
# str = 1
# val = 1
# for i in range(n):
#     for j in range(spc):
#         print(' ',end=' ')
#     for k in range(str):
#         print(val,end=' ')
#         val+=1 
#         if val>9:val=1
#     print()
#     spc-=1
#     str+=2 
# n :4
#       1 
#     2 3 4 
#   5 6 7 8 9 
# 1 2 3 4 5 6 7   

# n = int(input("n :"))
# for i in range(n):
#     val = 1
#     for j in range(n-1-i):
#         print(' ',end=' ')
#     for k in range(2*i+1):
#         print(val,end=' ')
#         val+=1 
#         if val>9:val=1
#     print()
# n :4
#       1 
#     1 2 3 
#   1 2 3 4 5 
# 1 2 3 4 5 6 7   
# 
# n = int(input("n :"))
# for i in range(n):
#     val = 1
#     for j in range(n-1-i):
#         print(' ',end=' ')
#     for k in range(2*i+1):
#         print(val,end=' ')
#         val+=1 
#         if val>9:val=1
#     print()  
# n = int(input('n: '))
# for i in range(n-1,-n,-1):
    # print('  '*((n-1)-i)+'* '* ((2*i)+1))
    # print('  '*(n-1-i)+'* '* (2*i+1))
    # print('  '*(i)+'* '*(2*(n-i)-1))
    # print('* '*(n-abs(i))+'  '*(abs(i)))
    # print('  '*(abs(i))+'* '*(n-abs(i)))

# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(val,end='   ')
#     print()
#     val+=1
# enter number4
#       1   
#     2   2   
#   3   3   3   
# 4   4   4   4      

# n = int(input("enter number"))
# val=1
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(val,end='   ')
#           val+=1
#           if val>9:val=1
#     print()
# enter number4
#       1   
#     2   3   
#   4   5   6   
# 7   8   9   1   

# n = int(input("enter number"))
# val=ord('A')
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(chr(val),end='   ')
#           val+=1
#     print()
# enter number4
#       A   
#     B   C   
#   D   E   F   
# G   H   I   J   
# 
# n = int(input("enter number"))
# val=ord('A')
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(chr(val),end='   ')
#     print()   
#     val+=1
# enter number4
#       A   
#     B   B   
#   C   C   C   
# D   D   D   D     

# n = int(input("enter number"))
# val=ord('A')+n-1
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(chr(val),end='   ')
#     print()   
#     val-=1
# enter number4
#       D   
#     C   C   
#   B   B   B   
# A   A   A   A   

# import math
# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(i+1):
#           print(math.comb(i,k),end='   ')
#     print()  
# enter number5
#         1   
#       1   1   
#     1   2   1   
#   1   3   3   1   
# 1   4   6   4   1       

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n):  
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number5
# * * * * * 
# *       * 
# *       * 
# *       * 
# * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n):  
#         if i==0 or i==n-1 or j==0 or j==n-1 or i==j or i+j==n-1:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number9
# * * * * * * * * * 
# * *           * * 
# *   *       *   * 
# *     *   *     * 
# *       *       * 
# *     *   *     * 
# *   *       *   * 
# * *           * * 
# * * * * * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n):  
#         if i==0 or i==n-1 or j==0 or j==n-1 or i==j or i+j==n-1 or i==n//2 or j==n//2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number10
# * * * * * * * * * * 
# * *       *     * * 
# *   *     *   *   * 
# *     *   * *     * 
# *       * *       * 
# * * * * * * * * * * 
# *     *   * *     * 
# *   *     *   *   * 
# * *       *     * * 
# * * * * * * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n):  
#         if i==0 or i==n-1 or j==0 or j==n-1  or i==n//2 or j==n//2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number9
# * * * * * * * * * 
# *       *       * 
# *       *       * 
# *       *       * 
# * * * * * * * * * 
# *       *       * 
# *       *       * 
# *       *       * 
# * * * * * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n):  
#         if i==0 or i==n-1 or j==0 or j==n-1  or (i==j and i+j==n-1):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number5
# * * * * * 
# *       * 
# *   *   * 
# *       * 
# * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n*2-1):  
#         if i==n-1 or i+j==n-1 or j-i==n-1:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number5
#         *         
#       *   *       
#     *       *     
#   *           *   
# * * * * * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n*2-1):  
#         if i==0 or i==j or i+j==2*n-2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number5
# * * * * * * * * * 
#   *           *   
#     *       *     
#       *   *       
#         *             

# n = int(input("enter number"))
# for i in range(n*2-1):
#     for j in range(n):  
#         if j==0 or i==j or i+j==2*n-2:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')          
#     print()  
# enter number5
# *         
# * *       
# *   *     
# *     *   
# *       * 
# *     *   
# *   *     
# * *       
# *             

n = int(input("enter number"))
for i in range(n*2-1):
    for j in range(n):  
        if i==j or i+j==n-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')          
    print() 