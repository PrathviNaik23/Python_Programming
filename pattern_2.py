# pattern for alphabets
# row = int(input("row :"))
# col = int(input("col :"))
# val = 65 #ord('A)
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
#     print()
#     val+=1  
#     if val>ord('Z'):
#         val=ord('A')  

'''kjhjkghjg'''

# row = int(input("row :"))
# col = int(input("col :"))

# for i in range(row):
#     val = 65 #ord('A)

#     for j in range(col):
#         print(chr(val),end=' ')
#         val+=1
#         if val>ord('Z'):
#             val=ord('A')
#     print()
    
# row :5
# col :6
# A B C D E F 
# A B C D E F 
# A B C D E F 
# A B C D E F 
# A B C D E F   

# row = int(input("row :"))
# col = int(input("col :"))
# val = 65 #ord('A)
# for i in range(row):

#     for j in range(col):
#         print(chr(val),end=' ')
#         val+=1
#         if val>ord('Z'):
#             val=ord('A')
#     print()

# row :4
# col :4
# A B C D 
# E F G H 
# I J K L 
# M N O P 

# row = int(input("row :"))
# col = int(input("col :"))
# val = ord('A')+row-1
# for i in range(row):
#     for j in range(col):
#         print(chr(val),end=' ')
       
#     print()
#     val-=1

# row :5
# col :5
# E E E E E 
# D D D D D 
# C C C C C 
# B B B B B 
# A A A A A     

# row = int(input("row :"))
# col = int(input("col :"))

# for i in range(row):
#     val = ord('A')+col-1
#     for j in range(col):
#         print(chr(val),end=' ')
#         val-=1
#     print()

# row :5
# col :5
# E D C B A 
# E D C B A 
# E D C B A 
# E D C B A 
# E D C B A 
    
# row = int(input("row :"))
# col = int(input("col :"))
# val = 1
# for i in range(row):
#     for j in range(col): 
#         if i%2==0:         
#             print(val,end=' ')
#         else:
#             print('*',end=' ')
#     print() 
#     if i%2==0:
#         val+=1 

# row :5
# col :4
# 1 1 1 1 
# * * * * 
# 2 2 2 2 
# * * * * 
# 3 3 3 3        

# row = int(input("row :"))
# col = int(input("col :"))
# for i in range(row):
#     val = 1
#     for j in range(col): 
#         if j%2==0:         
#             print(val,end=' ')
#             val+=1
#         else:
#             print('*',end=' ')
#     print() 

# row :4
# col :4
# 1 * 2 * 
# 1 * 2 * 
# 1 * 2 * 
# 1 * 2 *   

# row = int(input("row :"))
# col = int(input("col :"))
# val = 1
# count = 0
# for i in range(row):
#     for j in range(col): 
#         if count%2==0:         
#             print(val,end=' ')
#             count+=1
#             val+=1
#             if val>9:val=1
            
            
#         else:
#             print('*',end=' ')
#             count+=1
            
#     print()   

# row :5
# col :6
# 1 * 2 * 3 * 
# 4 * 5 * 6 * 
# 7 * 8 * 9 * 
# 1 * 2 * 3 * 
# 4 * 5 * 6 *     

# row = int(input("row :"))
# col = int(input("col :"))
# val = 1
# p = True
# for i in range(row):
#     for j in range(col): 
#         if p==True:         
#             print(val,end=' ')
#             val+=1
#             if val>9:val=1
#             p=False
#         else:
#             print('*',end=' ')
#             p = True
            
#     print()   

# 1 * 2 * 3 
# * 4 * 5 * 
# 6 * 7 * 8 
# * 9 * 1 * 
# 2 * 3 * 4     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if i>=j:         
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
            
#     print() 

# *         
# * *       
# * * *     
# * * * *   
# * * * * *  

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if j>=i:         
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
            
#     print()      

# enter number5
# * * * * * 
#   * * * * 
#     * * * 
#       * * 
#         * 

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if j==i:         
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
            
#     print()

# enter number5
# *         
#   *       
#     *     
#       *   
#         *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if (i+j)==n-1:         
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
            
#     print()

# enter number5
#         * 
#       *   
#     *     
#   *       
# *       

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n): 
#         if (i+j)>=n-1:         
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
            
#     print()  

# enter number5
#         * 
#       * * 
#     * * * 
#   * * * * 
# * * * * *     

n = int(input("enter number"))
for i in range(n):
    for j in range(n): 
        if (i+j)<=n-1:         
            print('*',end=' ')
        else:
            print(' ',end=' ')
            
    print() 

# enter number5
# * * * * * 
# * * * *   
# * * *     
# * *       
# *             