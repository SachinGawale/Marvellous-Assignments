'''
Write a program to display
1. Data type
2. Memory Adress
3. Size in bytes of variable entered by the user
'''
import sys

num = int(input())

print(type(num))
print(id(num))
print(sys.getsizeof(num))