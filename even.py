# entered num is even or odd

n = int(input("n :"))
# if n%2 == 0:
#     print(f"{n} is even number")
# else:
#     print(f"{n} is odd number")    

# Another logic
# if (n//2)*2 ==n:
#     print("even")
# else:
#     print("odd") 

# using bitwise &
# if n&1 ==0:
#     print("even")
# else:
#     print("odd")  

# bitwise 
# if n|1 ==n+1:
#     print("even")
# else:
#     print("odd")

# using right shipt and left shipt >> <<
# if (n>>1)<<1==n:  #n-1 == odd
#     print("even")
# else:
#     print("odd")

l1=['even','odd']
print(l1[n%2])    