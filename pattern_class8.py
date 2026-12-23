# n = int(input("enter number"))
# val = 1
# for i in range(n):
#     for j in range(n):        
#             print(str(val).zfill(len(str(n**2))),end=' ')
#             val+=1
#     print()

# enter number10
# 001 002 003 004 005 006 007 008 009 010 
# 011 012 013 014 015 016 017 018 019 020 
# 021 022 023 024 025 026 027 028 029 030 
# 031 032 033 034 035 036 037 038 039 040 
# 041 042 043 044 045 046 047 048 049 050 
# 051 052 053 054 055 056 057 058 059 060 
# 061 062 063 064 065 066 067 068 069 070 
# 071 072 073 074 075 076 077 078 079 080 
# 081 082 083 084 085 086 087 088 089 090 
# 091 092 093 094 095 096 097 098 099 100 

# n = int(input("enter number"))
# str = 1
# spc = n-1
# for i in range(n):
#     for j in range(spc):        
#             print(' ',end=' ')
#     for k in range(str):
#           print('*',end=' ')
#     print()
#     spc-=1
#     str+=2

# enter number4
#       * 
#     * * * 
#   * * * * * 
# * * * * * * * 

# optimized code
# n = int(input("enter number"))
# for i in range(n):
#     for j in range(n-1-i):        
#             print(' ',end=' ')
#     for k in range(2*i+1):
#           print('*',end=' ')
#     print()

# enter number4
#       * 
#     * * * 
#   * * * * * 
# * * * * * * *     

# n = int(input("enter number"))
# str = 2*n-1
# spc = 0
# for i in range(n):
#     for j in range(spc):        
#             print(' ',end=' ')
#     for k in range(str):
#           print('*',end=' ')
#     print()
#     spc+=1
#     str-=2

# enter number4
# * * * * * * * 
#   * * * * * 
#     * * * 
#       *     

# n = int(input("enter number"))
# for i in range(n):
#     for j in range(i):        
#             print(' ',end=' ')
#     for k in range(2*(n-i)-1):
#           print('*',end=' ')
#     print()

# enter number5
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         *     

# optimized code
# n = int(input("enter number"))
# for i in range(n):
#     print("* "*n)
# * * * * 
# * * * * 
# * * * * 
# * * * *

# n = int(input("enter number"))
# for i in range(1,n+1):
#     print((str(i)+' ')*n)
# enter number4
# 1 1 1 1 
# 2 2 2 2 
# 3 3 3 3 
# 4 4 4 4     

# n = int(input("enter number"))
# for i in range(1,n+1):
#     print('*'*i)
# enter number4
# *
# **
# ***
# ****

# n = int(input("enter number"))
# for i in range(n,0,-1):
#     print('* '*i)
# enter number4
# * * * * 
# * * * 
# * * 
# *     

# n = int(input("enter number"))
# for i in range(1,n+1):
#     print('  '*(n-i)+'* '*i)
# enter number4
#       * 
#     * * 
#   * * * 
# * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     print('  '*(n-1-i)+'* '*(2*i+1))
# enter number4
#       * 
#     * * * 
#   * * * * * 
# * * * * * * *     

# n = int(input("enter number"))
# for i in range(n):
#     print('  '*(i)+'* '*(2*(n-i)-1))
# enter number4
# * * * * * * * 
#   * * * * * 
#     * * * 
#       *  

# n = int(input("enter number"))
# for i in range(n-1,-n,-1):
#     for j in range(n-abs(i)):
#         print('*',end=' ')
#     print()
# enter number4
# * 
# * * 
# * * * 
# * * * * 
# * * * 
# * * 
# *     

# optimized code 
# n = int(input("enter number"))
# for i in range(n-1,-n,-1):
#     print('* '*(n-abs(i)))   
# enter number4
# * 
# * * 
# * * * 
# * * * * 
# * * * 
# * * 
# *     

# n = int(input("enter number"))
# for i in range(n-1,-n,-1):
#     for j in range(abs(i)):
#         print(' ',end=' ')
#     for k in range(n-abs(i)):
#         print('*',end=' ')
#     print() 
# enter number4
#       * 
#     * * 
#   * * * 
# * * * * 
#   * * * 
#     * * 
#       *        

# optimized
# n = int(input("enter number"))
# for i in range(n-1,-n,-1):
#     print('  '*abs(i)+'* '*(n-abs(i)))  
# enter number4
#       * 
#     * * 
#   * * * 
# * * * * 
#   * * * 
#     * * 
#       *     