# list input 
# n = int(input("n: "))
# l1 = []
# for i in range(n):
#     l1.append(int(input(f"val {i+1}: ")))
# print(l1)    

# n = int(input("n: "))
# l1 = [int(input(f"val {i+1}: ")) for i in range(n)]
# print(l1)


# l1 = list(map(int,input().split()))
# print(l1)

# n = int(input("n: "))
# l1 = list(map(int,input().split()))[:n]
# print(l1)

# l1 = []
# n = int(input("n: "))
# for i in range(n):
#     val = input(f"val {i+1}: ")
#     try:
#         l1.append(int(val))
#     except:
#         try:
#             l1.append(float(val))
#         except:
#             try:
#                 l1.append(complex(val))
#             except:
#                 l1.append(val)            
# print(l1)                

# n = int(input("n: "))
# l1 = eval(input())[:n]
# print(l1)

# sum of list elements
# n = int(input())
# l1 = list(map(int,input().split()))
# res = 0
# for i in l1:
#     res+=i
# print(res)    

# n = int(input())
# l1 = list(map(int,input().split()))
# even_sum = 0
# odd_sum = 0
# for i in l1:
#     if i%2==0:
#         even_sum+=i
#     else:
#         odd_sum+=i    
# print(even_sum,odd_sum)  
# 5
# 1 2 3 4 5
# 6 9

# adding only int
# l1 = [3,4.5,'don',1+2j,4] 
# res = 0
# for i in l1:
#     if type(i)==int:
#         res+=i 
# print(res)
# o/p :- 7        

# l1 = [3,4.5,'don',1+2j,4] 
# res = 0
# for i in l1:
#     if type(i)==int or type(i)==float: # or if isinstance(i,(int,float))
#         res+=i 
# print(res)
# o/p :- 11.5

# l1 = [10,3,5,0,2,0,5,0]
# zero_count = 0
# odd_count = 0
# even_count = 0
# for i in l1:
#     if i==0:
#         zero_count+=1
#     elif i%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(f"zero_count : {zero_count}, even_count : {even_count}, odd_count : {odd_count}")            
        
# l1 = [56,200,3,-4,-23,700,45]
# print(max(l1))

# l1 = [56,200,3,-4,-23,700,45]
# l1.sort()
# print(l1[-1])

# l1 = [56,200,3,-4,-23,700,45]
# if len(l1)>0:
#     large = l1[0]
#     for i in l1:
#         if i>large:
#             large = i
#     print(large)        

# l1 = [56,200,3,-4,-23,700,45]
# if len(l1)>0:
#     minimum = l1[0]
#     for i in l1:
#         if i<minimum:
#             minimum = i
#     print(minimum)        

# l1 = [12,35,56,78,90]
# l1.reverse()
# print(l1)

# l1 = [12,35,56,78,90]
# print(l1[::-1])

# l1 = [12,35,56,78,90]
# res = []
# for i in range(len(l1)-1,-1,-1):
#     res.append(l1[i])
# print(res)    

l1 = [12,35,56,78,90]
start = 0
end = len(l1)-1
while start<end:
    l1[start],l1[end] = l1[end],l1[start]
    start+=1
    end-=1
print(l1)    