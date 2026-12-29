# create a module as Arithmetic which contains 4 functions as Add(), Sub(), Mult() and Div(). All functions accepts two parameters as number and perform the operation.
# Write a program which call all the functions from arithmetic module by accepting the parameters from the user

from Arithmetic import Add, Sub, Mult, Div

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(Add(num1, num2))
print(Sub(num1, num2))
print(Mult(num1, num2))
print(Div(num1, num2))