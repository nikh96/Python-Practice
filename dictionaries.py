# Fundamentals: 
# What is a Dictionary -> a dictionary is a python data structure that stores information in key-value pairs. 
# student = {
#     "name": "Nikhil",
#     "age": 20,
#     "course": "Data Science",
#     "marks": 85
# }

# Think if a dictionary as a real-world record where piece of information has a label.

# Important Properties:
# 1. Dictionaries are mutable.
# 2. They store data as key-value pairs.
# 3. Keys must be unique. 
# 4. Values can be duplicated.
# 5. Keys must be hashable (e.g. strings, integers, or suitable tuples).
# 6. Values can be of any data type. 
# 7. Dictionaries preserve insertion order in modern Python. 
# 8. Dictionaries do not support positional indexing like lists.

# Creating Dictionaries 
# Method1 -> Curly braces 
# person = {
#     "name": "Aman",
#     "age": 21
# }

# Method2 -> dict() constructor 
# person = dict(name="Aman", age=21)

# Method3 -> Empty Dictionary 
# data = {} or data = dict() 

# Accessing Dictionary Values: 
# student = {
#     "name": "Nikhil",
#     "age": 20,
#     "marks": 85
# }
# print(student["name"])   # Nikhil 
# print(student["marks"])  # 85

# If key doesn't exist. 
# print(student["salary"])    # KeyError 
 
# Alternative => .get()
# print(student.get("salary"))     # None

# print(student.get("salary", 0))    # 0

# Difference between [] and .get():
# Operation                      Missing Key 
# student["salary"]              Raises KeyError
# student.get("salary")          Returns None 
# student.get("salary", 0)       Returns 0 

# Adding and updating values 
# Dictionaries are mutable, we can add or change entries. 
# student = {
#     "name": "Nikhil",
#     "age": 20
# }
# # Add a new key 
# student["course"] = "Data Science"
# print(student)
# # Update an existing key 
# student["age"] = 21
# print(student)

# Duplicate keys: 
# data = {
#     "name": "Aman",
#     "age": 20,
#     "age": 25
# }
# print(data)
# The later value replaces the earlier value. A dictionary cannot retain two separate entries with the same key. 

# data = {[1, 2]: "Hello"}   -> TypeError, Lists are mutable and unhashable. Dictionary keys must be hashable. 

# Dictionary Methods 
# student = {
#     "name": "Nikhil",
#     "age": 20, 
#     "marks": 85
# }

# 1. keys() -> Returns all dictionary keys. 
# print(student.keys())

# 2. values() -> Returns all values
# print(student.values())

# 3. items() -> Returns key-value pairs as tuples. 
# print(student.items())  # used for loops
# for key, value in student.items():
#     print(key, value)

# 4. update() -> Adds new entries or updates existing ones. 
# student.update({
#     "age": 21,
#     "course": "Data Science"
# })
# print(student)
# The existing age is updated, and course is added. 

# 5. pop() -> Removes a specified key and returns its value. 
# student = {
#     "name": "Nikhil",
#     "age": 20, 
#     "marks": 85
# }
# result = student.pop("age")
# print(result)    # 20
# print(student)

# We can provide a default for missing keys: 
# print(student.pop("salary",0))   # 0
# Without a default a missing keys raises KeyError. 

# 6. popitem() -> Removes and returns the last inserted key-value pair.
# student = {
#     "name": "Nikhil",
#     "age": 20,
#     "marks": 85
# }
# print(student.popitem())    # ('marks', 85)

# 7. setdefault() -> This method returns the value of a key if it exists. If it doesn't exist, it inserts the key with the specified default value.
# student = {
#     "name": "Nikhil",
#     "age": 20
# }
# result = student.setdefault("marks", 0)
# print(result)    # 0
# print(student)   # {"name": "Nikhil", "age": 20, "marks": 0}
# If the key already exists 
# student.setdefault("age", 25)
# print(student["age"])   # 20   -> it does not overwrite existing values. 

# 8. clear() -> Removes all dictionary entries. 
# student.clear()
# print(student)
 
# 9. copy() -> Creates a shallow copy 
# a = {"x": 10, "y": 20}
# b = a.copy() 
# b["x"] = 100
# print(a)    # ["x": 10, "y": 20]
# print(b)    # ["x": 100, "y": 20]

# Nested mutable objects, however, are shared in a shallow copy. 

# Quick Comparison 
# Method        Purpose
# keys()        Returns keys 
# values()      Returns values 
# items()       Returns key value pairs 
# update()      Adds or updates entries 
# pop()         Removes a specified key
# popitem()     Removes the last inserted pair
# setdefault()  Gets a value or inserts a default 
# clear()       Removes everything 
# copy()        Creates a shallow copy 

# Dictionary Iteration -> Iteration means accessing dictionary elements one by one using a loop. 
# student = {
#     "name": "Nikhil",
#     "age": 20,
#     "marks": 85,
# }
# for key in student:
    # print(key)   
# we get all the keys of student dictionary. 
# By default iterating over dictionary gives it keys.
# We can also explicitly use:
# for key in student.keys():
    # print(key)

# Iterating over values
# for value in student.values():
    # print(value)   # we'll get all the values of student dictionary. 

# Iterating over key-value pairs:
# for key, value in student.items():
    # print(key, ":", value)    # we'll get all the items as key:value from student dictionary using iteration by for loop. 

# using enumerate with dicitionaries. 
# for index, key in enumerate(student):
#     print(index, key, student[key])    # we'll get key-value pairs by its index number using enumerate().

# enumerate() generates the counter. It does not change the dictionary's keys.

# Modifying a dictionary during iteration
# data = {
#     "a": 10, 
#     "b": 20,
#     "c": 30
# }
# for key in data:
#     if key == "b":
#         del data[key]     # This raises RuntimeError because the dictionary's size changes during iteration.
# A safer approach for above: 
# for key in list(data):
#     if key == "b":
#         del data[key]
# list(data) creates a separate list of keys, so deleting dictionary entries during this loop is safe. 

# Nested dictionaries -> it's a dicitionary containing another dictionary as a value. 
# students = {
#     "student1": {
#         "name": "Aman",
#         "marks": 85
#     },
#     "student2": {
#         "name": "Rahul",
#         "marks": 90
#     },
#     "student3": {
#         "name": "Priya",
#         "marks": 95
#     }
# }
# Accessing Nested Values 
# print(students["student1"]["name"])   # Aman
# print(students["student2"]["marks"])  # 90 

# updating nested values 
# students["student1"]["marks"] = 92
# print(students)

# Adding a new nested entry : 
# students["student4"] = {
#     "name": "Neha", 
#     "marks": 88
# }

# Iterating over nested dictionaries. 
# for student_id, details in students.items():
#     print("ID:", student_id)
#     print("Name:", details["name"])
#     print("Marks:", details["marks"])
#     print()

# Calculating Average marks 
# students = {
#     "Aman": {"maths": 80, "python": 90},
#     "Rahul": {"maths": 70, "python": 85},
#     "Priya": {"maths": 95, "python": 92}
# }
# for name, marks in students.items():
#     average = sum(marks.values()) / len(marks)
#     print(name, average)

# Dictionary Comprehensions -> Dictionary comprehension allows you to create dictionaries in a compact way.
# 1. Basic Syntax -> {key_expression: value_expression for item in iterable}
# Example: 
# numbers = [1, 2, 3, 4, 5]
# squares = {x: x**2 for x in numbers}
# print(squares)

# Dictionary comprehension with conditions: 
# Suppose we only want even numbers 
# numbers = [1, 2, 3, 4, 5, 6]
# even_squares = {
#     x: x**2
#     for x in numbers
#     if x % 2 == 0
# }
# print(even_squares)

# Transforming an existing dictionary
# prices = {
#     "apple": 100,
#     "banana": 40,
#     "mango": 80
# }
# discounted = {
#     product: price * 0.9
#     for product, price in prices.items()
# }
# print(discounted)   # This applies a 10% discount on every product. 

# Conditional Expressions
# marks = {
#     "Aman": 85, 
#     "Rahul": 35, 
#     "Priya": 92 
# }
# results = {
#     name: "Pass" if score >= 40 else "Fail"
#     for name, score in marks.items()
# }
# print(results)

# Dictionary References and shallow copies 
# a = {"x": 10, "y": 20}
# b = a 
# b["x"] = 100
# print(a)    # {"x": 100, "y": 20}
# print(b)    # {"x": 100, "y": 20}
# Both Variables refers to the same dictionary. 

# Shallow copy 
# a = {
#     "name": "Aman",
#     "marks": [80, 90]
# }
# b = a.copy()
# b["name"] = "Rahul"
# b["marks"].append(95)
# print(a)    # {"name": "Aman", "marks": [80, 90, 95]}
# print(b)    # {"name": "Rahul", "marks": [80, 90, 95]}
# b["name"] = "Rahul" changes only the copied dictionary.
# b["marks"].append(95) modifies a shared nested list. 

# deep copy 
# import copy 
# a = {
#     "name": "Aman", 
#     "marks": [80, 90]
# }
# b = copy.deepcopy(a) 
# b["marks"].append(95)
# print(a)    # {"name": "Aman", "marks": [80, 90]}
# print(b)    # {"name": "Aman", "marks": [80, 90, 95]}

# Question 1: 
# data = {"a": 10, "b": 20, "c": 30}
# for key in data:
#     print(key, data[key] + 5)   
# Output : 
# a 15
# b 25
# c 35

# Question 2: 
# data = {"x": 10, "y": 20}
# result = data.setdefault("x", 100)
# print(result)   # 10
# print(data)     # {"x": 10, "y": 20}

# Question 3:
# numbers = [1, 2, 3, 4, 5, 6]
# result = {
#     x: x * 10
#     for x in numbers 
#     if x % 2 == 0
# }
# print(result)   # {2: 20, 4: 40, 6: 60}

# Question 4:
# a = {"x": [1, 2, 3]}
# b = a.copy()
# b["x"][0] = 100
# print(a)              # {"x": [100, 2, 3] 
# Original dictionary changed because 'b' is a shallow copy and inner list is shared in the shallow copy
# We've to create deepcopy() by importing copy if we do not want to change the original dictionary

# Question 5:
# data = {
#     "A": {"marks": 80},
#     "B": {"marks": 90}
# }
# for name, details in data.items():
#     details["marks"] += 5
# print(data)  
# Output -> 
# data = {
#     "A": {"marks": 85},
#     "B": {"marks": 95}
# }

