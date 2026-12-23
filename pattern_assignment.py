# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print(val,end=' ')
#         else:
#             print(' ',end=' ')
            
#     print() 
#     val+=1

# enter number5
# 1         
# 2 2       
# 3 3 3     
# 4 4 4 4   
# 5 5 5 5 5     

# n = int(input("enter number"))
# for i in range(n):
#     val = 1
#     for j in range(n): 
#         if i>=j:         
#             print(val,end=' ')
#             val+=1
#         else:
#             print(' ',end=' ')
        
            
            
#     print() 

# enter number5
# 1         
# 1 2       
# 1 2 3     
# 1 2 3 4   
# 1 2 3 4 5     

# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print(val,end=' ')
#             val+=1
#             if val>9:val=1
#         else:
#             print(' ',end=' ')
            
            
            
#     print() 

# enter number5
# 1         
# 2 3       
# 4 5 6     
# 7 8 9 1   
# 2 3 4 5 6     
    
# n = int(input("enter number"))
# val = ord('A')
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print(chr(val),end=' ')
        
#         else:
#             print(' ',end=' ')   
#     print() 
#     val+=1

# enter number5
# A         
# B B       
# C C C     
# D D D D   
# E E E E E 

# n = int(input("enter number"))
# for i in range(n):
#     val = ord('A')
#     for j in range(n): 
#         if i>=j:         
#             print(chr(val),end=' ')
#             val+=1
#         else:
#             print(' ',end=' ')   
#     print() 

# enter number5
# A         
# A B       
# A B C     
# A B C D   
# A B C D E   

# n = int(input("enter number"))
# val = ord('A')
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print(chr(val),end=' ')
#             val+=1
#         else:
#             print(' ',end=' ')   
#     print() 

# enter number5
# A         
# B C       
# D E F     
# G H I J   
# K L M N O 

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print(n,end=' ')
    
#         else:
#             print(' ',end=' ')   
#     print() 
#     n-=1
     
# n = int(input("enter number"))
# val=ord("A")
# for i in range(n):
#     for j in range(n): 
#         if i==j: 
#             val+=1        
#             print(chr(val),end=' ')
#         else:
#             print(' ',end=' ')   
#     print() 

# n = int(input("enter number"))

# for i in range(n):
#     val=ord("A")+n-1
#     for j in range(n): 
#         if i<j:        
#             print(chr(val),end=' ')
#             val-=1
#         else:
#             print(' ',end=' ')   
#     print() 

# enter number4
#   D C B 
#     D C 
#       D         

# n = int(input("enter number"))
# for i in range(n):
#     val=n
#     for j in range(n): 
#         if (i+j)>n-1:        
#             print(val,end=' ')
#             val-=1
#         else:
#             print(' ',end=' ')   
#     print()

# enter number5
          
#         4 
#       4 3 
#     4 3 2 
#   4 3 2 1 

# n = int(input("enter number"))
# for i in range(n):
#     val=ord("A")
#     for j in range(n): 
#         if (i+j)<=n-1:        
#             print(chr(val),end=' ')
#             val+=1
#         else:
#             print(' ',end=' ')   
#     print()

#  enter number4
# A B C D 
# A B C   
# A B     
# A  

# n = int(input("enter number"))
# val = n
# for i in range(n):

#     for j in range(n): 
#         if (i+j)==n-1:        
#             print(val,end=' ')
#             val-=1
#         else:
#             print(' ',end=' ')   
#     print()

# enter number5
#         5 
#       4   
#     3     
#   2       
# 1          

# n = int(input("enter number"))
# for i in range(n):
#     val = n
#     for j in range(n): 
#         if i<=j:        
#             print(val,end=' ')
#             val-=1
#         else:
#             print(' ',end=' ')   
#     print()

# enter number4
# 4 3 2 1 
#   4 3 2 
#     4 3 
#       4     

# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n): 
#         if i<=j:        
#             print(val,end=' ')
#         else:
#             print(' ',end=' ')   
#     print()
#     val+=1

# enter number4
# 1 1 1 1 
#   2 2 2 
#     3 3 
#       4 

# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n): 
#         if i<=j:        
#             print(val,end=' ')
#         else:
#             print(' ',end=' ')   
#     print()
#     val+=1

# enter number4
# 1 1 1 1 
#   2 2 2 
#     3 3 
#       4     

# n = int(input("enter number"))
# val = ord("Z")
# for i in range(n):
#     for j in range(n): 
#         if i==j:        
#             print(chr(val),end=' ')
#         else:
#             print(' ',end=' ')   
#     print()
#     val-=1

# enter number4
# Z       
#   Y     
#     X   
#       W     

n = int(input("enter number"))
val = ord("A")+n-1
for i in range(n):
    for j in range(n): 
        if i<=j:        
            print(chr(val),end=' ')
        else:
            print(' ',end=' ')   
    print()
    val-=1

# enter number5
# E E E E E 
#   D D D D 
#     C C C 
#       B B 
#         A 