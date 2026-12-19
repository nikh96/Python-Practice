# Tuples -> built-in data structure as Lists. 
# There is a Fundamental difference between Tuples and Lists. 

# numbers = [10, 20, 30, 40]
# numbers[0] = 100
# print(numbers)      # [100, 20, 30, 40]

# List is mutable that's why it modifies their elements. 

# numbers = (10, 20, 30, 40)
# numbers[0] = 100 
# print(numbers)    # It raises TypeError since Tuples is immutable. 

# Properties of Tuples: 
# Property                 Tuple 
# Ordered                  Yes 
# Mutable                  No
# Duplicates               Allowed
# Indexing                 Supported 
# Slicing                  Supported
# Different data types     Allowed 

# Method of Creating a tuple. 
# 1. With Parentheses 
# a = (10, 20, 30)  # Python automatically creates a tuple as it is.

# Single element tuple 
# a = (10,)
# print(type(a))    # tuple  
 
# a = (10)
# print(type(a))   # int
# comma is mandatory for creating single element tuple.

# a = ()    # -> Emtpy tuple
# Using tuple: 
# a = tuple([10, 20, 30])   

# tuples are created by commas. () are for grouping.

# Tuple indexing and slicing:
# numbers = (10, 20, 30, 40, 50)
# print(numbers[0])   # 10 
# print(numbers[2])   # 30
# print(numbers[4])   # 50 

# Negative Indexing 
# numbers = (10, 20, 30, 40, 50)
# print(numbers[-1])   # 50
# print(numbers[-2])   # 40 

# Slicing: Syntax -> tuple[start:stop:step]
# numbers = (10, 20, 30, 40, 50, 60)
# print(numbers[1:4])    # (20, 30, 40)
# print(numbers[:3])     # (10, 20, 30)
# print(numbers[::2])    # (10, 30, 50)
# print(numbers[::-1])   # (60, 50, 40, 30, 20, 10)

# Slicing does not modify original tuple, it returns new tuple instead. 

# Concept Practice 
# data = (10, 20, 30, 40, 50, 60, 70, 80)
# first_three = data[:3]
# print(first_three)   # (10, 20, 30)
# last_four = data[-4:]
# print(last_four)     # (50, 60, 70, 80)
# alternate = data[::2]
# print(alternate)     # (10, 30, 50, 70)
# reverse = data[::-1]
# print(reverse)       # (80, 70, 60, 50, 40, 30, 20, 10)
# two_six = data[2:6]
# print(two_six)       # (30, 40, 50, 60)

# Tuple Methods 
# count() -> counts occurrences 
# numbers = (10, 20, 10, 30, 10, 40)
# print(numbers.count(10))    # 3
# print(numbers.count(50))    # 0

# index() -> returns the index of the first occurrence 
# numbers = (10, 20, 10, 30, 40)
# print(numbers.index(10))    # 0
# print(numbers.index(30))    # 3 
# If the element doesn't exist, index() raises a ValueError. 

# Search Range: 
# numbers = (10, 20, 10, 30, 10)
# print(numbers.index(10, 1))  # 2
# Here python starts searching from index 1. 

# count() and index() do not modify the original tuple. 

# Tuple operators and membership 
# 1. Concatenation(+) -> We can join two tuples using +. 
# a = (10, 20, 30)
# b = (40, 50, 60)
# result = a + b 
# print(result)    # (10, 20, 30, 40, 50, 60)
# '+' creates a new tuple does not modify original ones. 

# 2. Repetition(*) -> We can repeat elements using *. 
# numbers = (1, 2, 3)
# print(numbers * 3)      # (1, 2, 3, 1, 2, 3, 1, 2, 3)

# Membership Operators (in and not in) -> These check whether an element exist in a tuple or not. 
# numbers = (10, 20, 30, 40)
# print(20 in numbers)     # True 
# print(50 in numbers)     # False 
# print(50 not in numbers) # True 
# These Operators returns boolean values. 

# Built-in Function with tuples. 
# numbers = (10, 20, 30, 40, 50)
# print(len(numbers))     # 5 
# print(min(numbers))     # 10 
# print(max(numbers))     # 50 
# print(sum(numbers))     # 150 

# Two more useful functions. 
# values = (True, True, False) 
# print(any(values))     # True 
# print(all(values))     # False
# any() returns 'True' if at least one element is truthy. 
# all() returns 'True' only if all elements are truthy. 
# 0, False, None, 'empty collections' are Falsy. 

# Tuple Packing and Unpacking. 
# 1. Tuple packing -> When multiple values are assigned to a variable separated by commas, Python packs them into a tuple. 
# student = "Nikhil", 20, "Data Sciene"
# print(student)    # ("Nikhil", 20, "Data Science")

# 2. Basic unpacking -> We can extract tuple elements into individual variables. 
# student = ("Nikhil", 20, "Data Science")
# name, age, course = student 
# print(name)     # Nikhil 
# print(age)      # 20 
# print(course)   # Data Science 
# Important Rule :-> The number of variables must match the number of elements. 

# Extended unpacking using * 
# numbers = (10, 20, 30, 40, 50)
# first, *middle, last = numbers 
# print(first)    # 10 
# print(middle)   # [20, 30, 40]
# print(last)     # 50 
# 'Middle is a list not a tuple.'

# Another Example: 
# numbers = (10, 20, 30, 40, 50)
# first, second, *remaining = numbers 
# print(first)    # 10
# print(second)   # 20 
# print(remaining) # [30, 40, 50]

# Swapping variables using unpacking 
# a = 10
# b = 20 
# a, b = b, a 
# print(a)    # 20 
# print(b)    # 10 

# Nested Tuples -> A Tuple can contain other tuples. This is called a nested tuple. 
students = (
    ("Aman", 85, "A"),
    ("Rahul", 90, "A+"),
    ("Priya", 78, "B")
)
# # Accessing nested elements : 
# print(students[0])    # ("Aman", 85, "A")
# print(students[0][0]) # Aman 
# print(students[2][2]) # B

# Traversing Nested Tuples 
# for student in students:
#     name, marks, grade = student 
#     print(name, marks, grade) 

# Output of above code:
# Aman 85 A 
# Rahul 90 A+
# Priya 78 B 

# Tuple Immutability: An Important Exception 
# data = (10, 20, 30)
# data[0] = 100    # Produces a TypeError because you cannot replace an existing tuple element. 

# Consider this 
# data = (10, [20, 30], 40)
# data[1].append(50)
# print(data)    # (10, [20, 30, 50], 40)
# The Tuple itself is immutable. 
# The list stored inside tuple is mutable. 
# You modified the list, not the tuple's element reference. 
# this is still invalid data[1] = [100, 200]
# The tuple does not allow replacing its element. 

# Important: Immutability of a container does not automatically make every object inside it immutable. 

# Tuples as Dictionary Keys and Set Elements.
# Tuples can be uses as dictionary keys or set elements if all their elements are hashable. 
# locations = {
#     (28.6139, 77.2090): "Delhi",
#     (19.0760, 72.8777): "Mumbai"
# }
# print(locations[(28.6139, 77.2090)])   # Delhi

# tuples containing only hashable elements can themselves be hashable.
# data = (10, [20, 30])
# my_dict = {data: "Example"}   # TypeError because the inner list is unhashable. 

# Quick Revision Tuple vs List: 
# Feature        List         Tuple 
# Syntax         [1, 2, 3]    (1, 2, 3)
# Mutable        Yes          No 
# Indexing       Yes          Yes 
# Slicing        Yes          Yes 
# Duplicates     Allowed      Allowed 
# Methods        Many         count().index()
# Dictionary key No           if hashable 
# Set Element    No           if hashable 

# Question Practice 
# data = (10, 20, [30, 40], 50)
# a, b, *c = data 
# c[0].append(60)
# print(a)     # 10
# print(b)     # 20
# print(c)     # [[30, 40, 60], 50]
# print(data)  # (10, 20, [30, 40], 50)

# Unpacking does not automatically create deep copies of nested objects. Both c[0] and data[2] refer to the same list. 