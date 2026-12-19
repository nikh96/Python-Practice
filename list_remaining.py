# Remaining topics in list 
# extend() -> adding multiple elements in list
# pop() -> return element after removing
# reverse() -> reverse List 
# clear() -> Empty List 
# copy() -> copy list 
# del -> Delete Elements or complete List 
# List unpacking 
# Nested Lists. 

# extend() vs append() 
# a = [1, 2, 3]
# a.append([4, 5])
# print(a)   # [1, 2, 3, [4, 5]]

# a = [1, 2, 3]
# a.extend([4, 5])
# print(a)   # [1, 2, 3, 4, 5]

# append() -> add whole object as an element
# extend() -> individually adds iterable elements. 

# a = [10, 20]
# a.append(30)         # [10, 20, 30]
# a.extend([40, 50])   # [10, 20, 30, 40, 50]
# a.append([60, 70])   # [10, 20, 30, 40, 50, [60, 70]]
# print(a)             # [10, 20, 30, 40, 50, [60, 70]]

# pop() method 
# # pop remove elements from a list and returns it. 
# a = [10, 20, 30, 40]
# x = a.pop()
# print(x)  # 40
# print(x)  # [10, 20, 30]
# Default behaviour -> removes last element. 
# with index remove
# a = [10, 20, 30, 40]
# x = a.pop(1)
# print(x) # 20 
# print(a) # [10, 30, 40]

# important difference between remove() vs pop()
# remove()                                    pop()
# Takes  Value                                Takes Index 
# Deletes first matching value                Deletes specified index 
# do not return removed value                 Returns Removed value 

# numbers = [10, 20, 30, 40, 50]
# x = numbers.pop(2)
# y = numbers.pop()
# print(x)         # 30
# print(y)         # 50
# print(numbers)   # [10, 20, 40]

# reverse() method -> in place reversing of original list. 
# numbers = [10, 20, 30, 40]
# result = numbers.reverse()
# print(numbers)      # [40, 30, 20, 10]
# print(result)       # None 

# reverse() modifies original list does not return any new list. 
# [::-1] returns reversed list, do not change original list. 

# a = [1, 2, 3, 4, 5]
# b = a.reverse()
# print(a)    # [5, 4, 3, 2, 1]
# print(b)    # None 
# print(a[::-1])   # [1, 2, 3, 4, 5]

# Expression             Original list Modify         Return 
# a.reverse()            Yes                          None
# a[::-1]                No                           New reversed list
# a.sort()               Yes                          None
# sorted(a)              No                           New sorted list 

# clear() method -> removes all elements of a list. 
# numbers = [10, 20, 30, 40]
# result = numbers.clear() 
# print(numbers)  # [] 
# print(result)   # None 

# In clear() method, list does delete it only empties instead. 
# clear() modifies original list 
# Return value -> None 

# a = [1, 2, 3, 4]
# b = a 
# a.clear() 
# print(a)    # [] 
# print(b)    # []
# print(a is b) # True

# del keyword (By Indexing)
# a = [10, 20, 30, 40]
# del a[1] 
# print(a)    # [10, 30, 40]


# Delete using slicing 
# a = [10, 20, 30, 40, 50]
# del a[1:4]
# print(a)     # [10, 50]

# Delete entire variable 
# a = [10, 20, 30]
# del a 
# print(a)    # it shows NameError because variable is deleted. 

# numbers = [10, 20, 30, 40, 50, 60]
# del numbers[1]       # [10, 30, 40, 50, 60]
# del numbers [2:4]    # [10, 30, 60]
# print(numbers)       # [10, 30, 60]