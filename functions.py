# Functions 

# def add(a, b):
#     result = a + b 
#     print(result)

# add(10, 20)
# add(50, 60)
# add(100, 200)

# Functions -> Code Reusability

# Syntax of Functions :-
# def function_name(parameters):
#   Statements
#   return result 

# Components of Function :-
# Component             Meaning
# def                   keyword for function defining
# function_name         name of function
# Parameters            input taken by function
# Function body         Instructions
# return                returning result to caller 

# Example => 
# def square(number):
#     result = number ** 2 
#     return result 

# n = int(input("Enter number: "))
# answer = square(n)
# print(answer)

# Function definitions:
# def greet():
#     print("Hello!")    # Function Created 

# greet()   # Function called 

# ====== Parameters and Arguments ====== # 
# def greet(name):
#     print("Hello", name)

# greet("Nikhil")
# name = Parameter
# "Nikhil" = Argument 
# Parameter is the variable which is written in function definition 
# Argument is the actual value which passes through function calling. 

# Multiple Parameters 
# def student_info(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# student_info("Nikhil", 20, "Data Science")

# return vs print() in function 

# Example of using print() :-
# def add(a, b):
#     print(a + b)
# result = add(10, 20)
# print("Result:", result)
# Output 30 and Result: None 
# Function prints 30 on screen but does not return anything that's why it's automatically returns None. 

# Example of using return :-
# def add(a, b):
#     return a + b 
# result = add(10, 20)
# print("Result:", result)
# Output => Result: 30 

# Main difference => 
# print()                                          return 
# It displays output on screen                     returns value to caller from functions.
# does not return any value                        it returns a value 
# can't store result directly to any variable.     can store result to any variable 
# not compulsary for functions to stop execution.  when return executes function got terminated. 

# def example():
#     return 10
#     print("Hello")
# example()
# it doesn't print "Hello" because function got terminated after return statement.

# Default parameters => Sometimes we want that function uses some default argument in lack of any other arguemnts.
# def greet(name="Guest"):
#     print("Welcome", name)
# greet("Nikhil")       # Welcome Nikhil 
# greet()               # Welcome Guest
# Guest is default parameter 
# if we provide any argument so default argument will be replaced by that. 

# Invalid statement :-
# def student(name="Guest", age):
#   print(name, age)

# Valid statement :-
# def student(name, age=19):
#   print(name, age)

# # ====== Types of Function Arguments ====== # 
# def student(name, age, course):
#     print(name) 
#     print(age)
#     print(course)

# student(20, "Nikhil", "Data Science")

# Mapping 
# Parameter       Argument 
# name            "Nikhil"
# age              20 
# course          "Data Science"

# If we change the order then values will also change 

# Keyword Arguments :-
# jab ham parameter ka naam explicitly specify karke value pass karte hain, use keyword arguement kahte hain. 

# def student(name, age, course):
#     print(name)
#     print(age)
#     print(course)

# student(
#     age = 20,
#     course = "Data Science",
#     name = "Nikhil"
# )

# order change karne ke baad bhi output correct hai
# Python Parameter names ke basis par values assign karta hai. 

# Positional and Keyword arguements together. 
# def student(name, age, course):
#     print(name, age, course)

# student("Nikhil", age=20, course="Data Science")

# above code is valid but 
# student(name="Nikhil", 20, "Data Science")  # Invalid 
# Positional arguments ko keyword arguments ke baad nahi rakh sakte. 

# Default Arguments :-
# def calculate(a, b=10)
#     return a + b 

# print(calculate(5))    #15
# print(calculate(5, 20))  # 25
# print(calculate(a=5))   # 15
# print(calculate(a=5, b=30))  # 35 

# yaha b ki default value 10 hai agar ham b ki value alag se provide nahi karte to b=10 use hoga. 

# ==== *args ==== # 
# *args function ko variable number of positional arguments accept karne deta hai
# def add(*args):
#     print(*args)
    
# add(10, 20, 30, 40)   # args is a tuple 
# Python function ko mile hue positional arguments ko automatically tuple mein pack kar deta hai. 

# def add(*args):
#     total = sum(args)
#     return total 

# print(add(10, 20))
# print(add(10, 20, 30))
# print(add(10, 20, 30, 40, 50))

# Function one but arguments have variable quantity. 

# ==== normal parameters with *args :-
# def student(name, *marks):
#     print("Name:", name)
#     print("Marks:", marks)

# student("Nikhil", 85, 90, 95)
# Name = Nikhil 
# Marks = tuple 

# *args ka naam compulsary nahi hai ham uski jagah par *numbers, *values bhi likh sakte hain. 
# *args bus conventional name hai. 

# ==== **kwargs ==== # 
# agar hame function mein variable number of keyword arguments pass karne hain. 
# we use **kwargs for this. 

# def student(**kwargs):
#     print(kwargs)

# student(name="Nikhil", age=20, course="Data Science")

# *args => tuple
# **kwargs => dictionary 

# Example => 
# def student_info(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)

# student_info(
#     name="Nikhil",
#     age=20,
#     course="Data Science",
#     marks=90
# )

# Combining Normal parameters, *args and **kwargs. we can use all three at once. 
# def student(name, *marks, **details):
#     print("Name:", name)
#     print("Marks:", marks)
#     print("Details:", details)

# student(
#     "Nikhil",
#     85, 90, 95,
#     age=20,
#     course="Data Science"
# )

# In above example :-
# 'name' is a normal parameter. 
# 'marks' will be collected as tuple. 
# 'details' will be collected as dictionary. 

# ==== Argument Unpacking ==== # 
# we can unpack list, tuples and dictionary in a function call. 

# for List / tuple *:-
# def add(a, b, c):
#     return a + b + c 

# numbers = [10, 20, 30]
# print(add(*numbers))

# *numbers list ke elements ko alag positional arguments ki tarah pass karta hai. 

# for dictionary **:-
# def student(name, age):
#     print(name, age)

# data = {
#     "name": "Nikhil", 
#     "age": 20
# }
# student(**data)

# **data dictionary ke keys ko parameter names aur values ko arguments ki tarah pass karta hai. 

# Quick Revision 
# Feature          *args                           **kwargs 
# Accepts          Variable positional Arguments   Variable keyword arguments
# Collects info    Tuple                           Dictionary
# Example          add(10, 20, 30)                 student(name="Nikhil", age=20)
# Unpacking        *list                           **dictionary

# Advanced Arguement types 
# Positional only and keyword-only arguements.

# 1. Positional-only arguements (/) :-
# Python mein '/' ka use karke specify kar sakte hain ki particular parameters ko sirf position ke through pass kiya jaa sakta hai. 
# def calculate(a, b, /):
#     return a + b 

# print(calculate(10, 20))  # Valid 
# print(calculate(a=10, b=10))  -> it gives TypeError because a and b are positional-only arguments. 

# 2. Keyword-only arguments(*)
# * ke baad wale parameters ko keyword ke through hi pass karna hota hai. 

# def student(name, *, age, course):
#     print(name, age, course)

# student("Nikhil", age=20, course="Python")  # it's valid 

# student("Nikhil", 20, "Python")   # Invalid, age and course are key-word only parameters. 

# 3. Combining both -:
# def example(a, b, /, c, *, d, e):
#     print(a, b, c, d, e)

# example(10, 20, 30, d=40, e=50)    # Valid Output 

# Lambda Functions 
# These are anonymous functions (unnamed). ye small operations ko compact form me define karne ke kaam me aate hain. 
# square = lambda x: x * x 
# print(square(5))
# print(square(10))

# syntax of lambda function :- lambda arguments: expression 

# In Lambda :-
# lambda is a keyword 
# Sirf ek expression hota hai 
# Expression ka result automatically return hota hai. 
# Multiple statements nahi likh sakte. 

# 2. Multiple Arguments 
# add = lambda a, b: a + b 
# print(add(10, 20))

# 3. Conditional Arguments 
# check = lambda x: "Even" if x % 2 == 0 else "Odd"
# print(check(10))
# print(check(7))

# 4. Lambda with sorting 
# students = [
#     ("Aman", 85),
#     ("Rahul", 70),
#     ("Priya", 95),
#     ("Neha", 80)
# ]
# students.sort(key=lambda x: x[1])
# print(students)
# Key=lambda x: x[1] -> iska mtlab ki sorting second element(marks) ke basis par hogi. 


