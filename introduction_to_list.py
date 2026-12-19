# numbers = [10, 20, 30, 40, 50]
# numbers[1] = 100 
# print(numbers[1:4])           # 100, 30, 40 
# print(numbers[-1])               # 50

# a = [1, 2, 3, 4, 5]
# b = a 
# b.append(6) 
# print(a)    # [1, 2, 3, 4, 5, 6]
# print(b)    # [1, 2, 3, 4, 5, 6]
# print(a is b)   # True 

# References and object identity : 
# a = [1, 2, 3, 4, 5]
# b = a (python does not create another list for b infact a and b are referring to same list object).
# == means values are equal 
# 'is' means same object 

# a = [10, 20, 30]
# b = a.copy()
# b.append(40)
# print(a)        # [10, 20, 30]
# print(b)        # [10, 20, 30, 40]
# print(a is b)   # False
# print(a == b)   # False 

# a.copy() creates a new list. 
# both lists are independent. 

# Advanced shallow copy 
# a = [[1, 2], [3, 4]]
# b = a.copy()
# b[0].append(5)
# print(a)             # [[1, 2, 5], [3, 4]]
# print(b)             # [[1, 2, 5], [3, 4]]
# print(a is b)        # False
# print(a[0] is b[0])  # True

# a.copy() creates only outer copy of list not inner copy of list. 
# a[0] is b[0] -> True (because of same inner list).
# When we implied b[0].append(5) then original list also changed. 
# b = a -> same object 
# b = a.copy() -> shallow copy 
# b = copy.deepcopy(a) -> deep copy 

# For Deep Copy 
# import copy 
# a = [[1, 2], [3, 4]]
# b = copy.deepcopy(a)
# b[0].append(5)
# print(a)   # [[1, 2], [3, 4]]
# print(b)   # [[1, 2, 5], [3, 4]]
