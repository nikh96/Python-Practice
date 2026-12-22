# Assesment 1 => Student's marks Managing system. 
students = {
    "Aman": [85, 90, 78],
    "Rahul": [35, 40, 45],
    "Priya": [95, 92, 98],
    "Neha": [60, 70, 65],
    "Karan": [30, 25, 40]
}

# make three empty dictionaries
averages = {}    # Stores Student's averages 
results = {}     # Performance Status of Student's 
totals = {}      # Total Marks of Student's

# # Example of above dictionaries
# '''
# averages = {
#     "Aman": 84.33,
#     "Rahul: 40.0,
#     "Priya: 95.0
# }
# results = {
#     "Aman": "Distinction",
#     "Rahul": "Pass",
#     "Priya": "Distinction"
# }
# totals = {
#     "Aman": 253, 
#     "Rahul": 120,
#     "Priya": 285
# }
# Currently these dictionaries are empty. we fill values inside the loop below. 
# '''

for name, marks in students.items():   # .items() -> gives key, value pairs in dictionary
    total = sum(marks)
    average = total / len(marks)

    # Store calculated values in dictionary. 
    totals[name] = total 
    averages[name] = average 

    # Classification using Conditional Statements 
    if average >= 80:
        status = "Distinction"
    elif average >= 40:
        status = "Pass"
    else:
        status = "Fail"

    results[name] = status

topper = max(averages, key=averages.get)

# max() chooses large element 
# iteration over dictionary gives us keys. 
# key=averages.get tell python to compare keys by its value. 
# topper = "Priya"

# This Technique is also used in Product sales, employee salaries, highest scores, frequency analysis and etc. 

# Counting Students 
passed = sum(
    1 for status in results.values()
    if status == "Pass" or status == "Distinction"
)

# results.values() -> gives all the statuses. 
# '''
# [
#     "Distinction",
#     "Pass",
#     "Distinction",
#     "Pass",
#     "Fail"
# ]
# '''

# Understand this expression 
# '''
# 1 for status in results.values()
# if status == "Pass" or status == "Distinction"
# '''
# Above loop generates 1 for each student whose status is "Pass" or "Distinction".
# Generated values : 1, 1, 1, 1
# sum(1, 1, 1, 1) = 4 
# passed = 4 

# in same way 
failed = sum(
    1 for status in results.values()
    if status == "Fail"
)

# and 
distinction = sum(
    1 for status in results.values()
    if status == "Distinction"
)

# Note :- sum(1 for ....) it's a countine technique. It is called Generator Expression too

# Formatted Printing 
# Column alignment 
# print(f"{"Name":<12} {"Total":<10} {"Average":<12} {"Status"}")
# In this above print statement :-
# '''
# Name is a string. 
# <12 ka mtlab hai ki use 12 characters ki jagah me left align karna hai.
# <10 ka mtlab hai ki 10 characters ki jagah. 
# <12 ka mtlab hai ki fir se 12 characters ki jagah. 
# '''

# Example :-
# print(f"{"Aman":<12}|{"253":<10}|{"84.33":<12}")
# '|' for differentiating columns 

# Visual Difference of Alignment :-
# '''
# Left Aligned:       Aman__________
# Right Aligned:      __________Aman
# Center Aligned:     _____Aman_____
# '''
# Underspaces is for understanding empty spaces. 

# Alignment Symbols :-
# '<' -> Left Alignment 
# '>' -> Right Alignment 
# '^' -> Center Alignment 

# Controlling Decimal Places 
# average = 84.33333333
# print(f"{average:.2f}")   # 84.33

# : => Starts Formatting 
# .2 => Tells 2 decimal Places 
# f => Tells floating-point formatting. 

# some more examples => 
# print(f"{average:.1f}")    # 84.3
# print(f"{average:.2f}")    # 84.33
# print(f"{average:.3f}")    # 84.333

# Making Tables with Dynamic Values
# name = "Aman"
# total = 253
# average = 84.33333333
# status = "Distinction"
# print(f"{name:<12} {total:<10} {average:<12.2f} {status}")

# Output : 
# name        total     average     status     
# Aman        253       84.33       Distinction

# The above technique is used in whole programme 

# Displaying Final Table : 
print(f"{"Name":<12} {"Total":<10} {"Average":<12} {"Status"}")
print("-" * 65)

for name in students:
    print(f"{name:<12} {totals[name]:<10} "
          f"{averages[name]:<12.2f} {results[name]}")
print("-" * 65)
print("Total Students :", len(students))
print("Passed         :", passed)
print("Failed         :", failed)
print("Distinction    :", distinction)
print(f"Topper         : {topper} "
      f"({averages[topper]:.2f})")

