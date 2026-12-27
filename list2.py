# count of target element
# l1 = [10,20,10,100,10,40]
# target = int(input())
# count = 0
# for i in l1:
#     if i==target:
#         count+=1
# print(count)

# l1 = [10,20,10,100,10,40]
# target = int(input())
# count = len([x for x in l1 if x==target])
# print(count)          

# l1 = [10,20,10,100,10,40]
# d1 = {}
# for i in l1:
#     d1[i] = l1.count(i)
# print(d1)
# # {10: 3, 20: 1, 100: 1, 40: 1}

# l1 = [10,20,10,100,10,40]
# d1 = {i:l1.count(i) for i in l1}
# print(d1)

# l1 = [10,20,10,100,10,40]
# d1 = {}
# for i in l1:
#      d1[i]=d1.get(i,0)+1
# print(d1)    

# remove duplicate in list
# l1 = [10,20,10,30,40,50,30,20]
# l2 = []
# for i in l1:
#     if i not in l2:
#         l2.append(i)
# print(l2)
# # [10, 20, 30, 40, 50]

# l1 = [10,20,10,30,40,50,30,20]
# print(list(dict.fromkeys(l1)))
# [10, 20, 30, 40, 50]

# l1 = [10,20,10,30,40,50,30,20]
# for i in range(len(l1)-1):
#     for j in range(i+1,len(l1)):
#         if l1[i] == l1[j]:
#             l1[j] = None
# while l1.count(None)>0:
#     l1.remove(None)            
# print(l1)            
# [10, 20, 30, 40, 50]

# l = [-15,-1,10,12,15,17]
# res = []
# p = 0
# for i in l:
#     if i>0:
#         p=i
#         break
# for j in range(p,max(l)+1):
#     if j not in l:
#         res.append(j)    
# print(res)

# [11, 13, 14, 16]

# l = [2,1,5,7,4,3]
# target = 6
# l2=[]
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]+l[j]==target:
#             l2.append((l[i],l[j]))
# print(l2)            

# l = [1,2,3,1,2,42,1,7,7,10]
# d1 = {}
# max = [0,0]
# for i in l:
#     d1[i]=l.count(i)
#     if d1[i]>max[1]:
#         max[0]=i
#         max[1]=d1[i]

# print(max[0])

# l = [5,7,2,15,25,3,1]
# res = []
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[j]>l[i]:
#             res.append(l[j])
#             break
#     else:
#         res.append(-1)
# print(res) 

# l = [5,7,2,15,25,3,1]
# res = []
# for i in range(len(l)):
#     temp = True
#     for j in range(i+1,len(l)):
#         if l[j]>l[i]:
#             res.append(l[j])
#             temp = False
#             break
#     if temp:
#         res.append(-1)
# print(res) 

l = [10,5,7,13,2,1]
n = int(input("n :"))