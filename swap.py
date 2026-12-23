a = int(input("a :"))
b = int(input("b :"))
c = int(input("c :"))

print(f"Before swap\n a: {a}\tb: {b}\tc: {c}")
# Using temporary variable
# d = a
# a = c
# c = b
# b = d

# Without using temp variable / usong + -
# a = a+b+c
# b=a-(b+c)
# c=a-(b+c)
# a=a-(b+c)

# using * //
# a = a*b*c
# b = a//(b*c)
# c = a//(b*c)
# a= a//(b*c)

# using ^ axor
# a=a^b^c
# b=a^b^c
# c=a^b^c
# a=a^b^c

# packing and unpacking 
a,b,c = c,a,b

print(f"After swap\n a: {a}\tb: {b}\tc: {c}")

# a,b,c = b,c,a
# print(a,b,c)


