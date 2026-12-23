# for i in range(1,1001):
#     if 1000%i==0:
#         print(i)

# GCD of two number
# a = int(input("a: "))
# b = int(input("b: "))
# hcf = 1
# for i in range(2,min(a,b)+1):
#     if a%i==0 and b%i==0:
#         hcf=i
# print(hcf)        
# a: 12
# b: 4
# 4    

# optimized GCD 
# a = int(input("a: "))
# b = int(input("b: "))
# while b!=0:
#     print(a,b)
#     a,b = b,a%b
# print(a)    

#LCM
# a = int(input("a: "))
# b = int(input("b: "))
# i = max(a,b)
# lcm = None
# while True:
#     if i%a==0 and i%b==0:
#         lcm=i
#         break
#     i+=max(a,b)
# print(lcm)    
# a: 12
# b: 8
# 24

