# row = int(input("row :"))
# col = int(input("col :"))

# for i in range(row):
#     val = 4
#     for j in range(col):
#         print(val,end=' ')
#         val-=1
#     print()

# col :5
# 4 3 2 1 0 
# 4 3 2 1 0 
# 4 3 2 1 0 
# 4 3 2 1 0    

# row = int(input("row :"))
# col = int(input("col :"))
# val = 1

# for i in range(row):
#     for j in range(col):
#         print(val,end=' ')
#         val+=1
#         if val>9:val=1
#     print()

# row = int(input("row :"))
# col = int(input("col :"))

# for i in range(row):
#     val = 1

#     for j in range(col):
#         print(val,end=' ')
#         val+=1
#         if val>9:val=1
#     print()

# row :3
# col :3
# 1 2 3 
# 1 2 3 
# 1 2 3  
# 

# row = int(input("row :"))
# col = int(input("col :"))

# for i in range(row):
#     val = ord('A')+col-1

#     for j in range(col):
#         print(chr(val),end=' ')
#         val-=1
#         if val>ord('Z'):val=ord('A')
#     print()  

# row :4
# col :4
# D C B A 
# D C B A 
# D C B A 
# D C B A      

row = int(input("row :"))
col = int(input("col :"))
val = 9
for i in range(row):

    for j in range(col):
        print(val,end=' ')
        val-=1
        if val<1:val=9
    print()

# row :4
# col :4
# 9 8 7 6 
# 5 4 3 2 
# 1 9 8 7 
# 6 5 4 3 