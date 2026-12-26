# 1. map() function :- har element par operation run karta hai
# numbers = [1, 2, 3, 4, 5]
# result = map(lambda x: x*2, numbers)
# print(list(result))

# Here :-
# lambda x: x*2 -> har number ko double karta hai.
# map() ye operation sabhi elements par lagata hai. 
# list() result ko list mein convert karta hai. 

# marks = [45, 60, 75, 80, 90]
# updated_marks = list(map(lambda x: x + 5, marks))
# print(updated_marks)

# 2. filter() -> Conditions ke basis par element select karna 
# keep only the element for which condition is True. 
# numbers = [10, 15, 20, 25, 30, 35]
# result = filter(lambda x: x > 20, numbers)
# print(list(result))

# Remember the difference :-
# map() -> elements ko transform karta hai. 
# filter() -> elements ko select karta hai. 

# 3. zip() -> Multiple iterables ko pair karna 
# names = ["Aman", "Riya", "Rahul"]
# marks = [85, 90, 78]
# result = list(zip(names, marks))
# print(result) 
# zip() -> Corresponding elements ko tuple mein pair karta hai. 
# agar iterable ki lengths alag hain, to normal zip() shortest iterable ke khatam hone par ruk jaata hai. 

# 4. enumerate() -> Index ke saath elements 
# subjects = ["Python", "Statistics", "Mathematics"]
# for index, subject in enumerate(subjects):
#     print(index, subject)

# agar counting 1 se shuru karni hai tab 
# for index, subject in enumerate(subjects, start=1):
#     print(index, subject)

names = ["Aman", "Riya", "Rahul", "Priya"]
marks = [35, 80, 55, 30]
students = list(zip(names, marks))
print(students)
passed = list(filter(lambda x: x[1] >= 40, students))
print(passed)
updated = list(map(lambda x: (x[0], x[1] + 5), passed))
print(updated)

for index, student in enumerate(updated, start=1):
    print(index, student[0], student[1])