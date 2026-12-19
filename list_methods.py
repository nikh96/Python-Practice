# a = [10, 20, 30, 20, 40]
# a.append(50)
# a.insert(1, 15)
# a.remove(20)
# print(a)        # [10, 15, 30, 20, 40, 50]
# print(a.count(20))  # 1
# print(a.index(30))  # 2

# remove(20) -> it removes first occurrence of element. 

# a = [5, 2, 8, 2, 9, 1]
# b = a.sort()
# print(a)   # [1, 2, 2, 5, 8, 9]
# print(b)   # None
# c = sorted(a)
# print(c)   # [1, 2, 2, 5, 8, 9]
# print(a)   # [1, 2, 2, 5, 8, 9]

# sort() vs sorted() -> both works for arranging list in ascending order but differs in behaviour. 
# sort() -> 
#   modifies original list
#   do not return any new list
#   Return value = None 
# a = [5, 2, 8, 1]
# b = a.sort()
# print(a) # [1, 2, 5, 8]
# print(b) # None 

# sorted() function
#   do not modify original list 
#   returns new sorted list
# a = [5, 2, 8, 1]
# b = sorted(a) 
# print(a) # [5, 2, 8, 1] 
# print(b) # [1, 2, 5, 8]

# Feature         sort()         sorted()
# Type            List method    Built-in function
# Original list   Modify         Unchanged 
# New list        No             Yes
# Return          None           Sorted list

# a.sort(reverse=True)    # sort in descending order 
# sorted(a, reverse=True) # returns new list in descending order

# List Aliasing vs Copying 
# a = [1, 2, 3]
# print(a)         # [1, 2, 3]
# b = a 
# print(b)         # [1, 2, 3]
# c = a.copy()
# print(c)         # [1, 2, 3]
# a.append(4)
# print(a)         # [1, 2, 3, 4]
# b.append(5)
# print(b)         # [1, 2, 3, 4, 5]
# c.append(6)
# print(c)         # [1, 2, 3, 6]
# print(a)         # [1, 2, 3, 4, 5]
# print(b)         # [1, 2, 3, 4, 5]
# print(c)         # [1, 2, 3, 6]