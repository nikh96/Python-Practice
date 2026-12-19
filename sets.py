# Sets in Python - Stores unique Elements. 

# numbers = {10, 20, 30, 20, 10}
# print(numbers)    # {10, 20, 30}

# 5 Important Properties of Sets: 
# 1. No Duplicate Elements Allowed. 
# 2. Sets are mutable. (we can add/remove elements).
# 3. Sets are unordered. 
# 4. Indexing and Slicing are not supported in Sets. 
# 5. Multiple Types Allowed.   {10, "Python", 20.5, True}

# Creating a set. 
# a = {10, 20, 30}
# b = set()    # Empty set
# a = set([10, 20, 30])

# {} -> Creates Empty dictionary not Empty set. 

# numbers = {10, 20, 30}
# numbers.add(40)
# numbers.update([50, 60, 70])
# print(numbers)     # {70, 40, 10, 50, 20, 60, 30}

# add() -> only adds one element
# update() -> adds multiple elements. it can add via iterable also. 

# Removing Elements 
# numbers = {10, 20, 30, 40}
# numbers.remove(20)
# print(numbers)      # {40, 10, 30}
# numbers.discard(50)
# print(numbers)      # {40, 10, 30}

# Importants methods for removing Elements in sets. 
# Method           Behaviour 
# remove(x)        Element remove; KeyError is Element is absent. 
# discard(x)       Element remove; it does not give any Error if element is absent. 
# pop()            removes any arbitrary element and returns it. pop() does not gurantee which element is removing. 
# clear()          it removes all elements. 

# Example: 
# numbers = {10, 20, 30, 40}
# print(numbers)     # {10, 20, 30, 40}
# numbers.remove(20)  # {10, 30, 40}
# numbers.discard(50)  # {40, 10, 30}
# numbers.pop()   
# print(numbers)     # {10, 30}

# Set Operation -> Mathematics Connection 
# A = {1, 2, 3, 4}
# B = {3, 4, 5, 6}

# Union: union() -> combines all unique elements of both the sets. 
# A.union(B)    # {1, 2, 3, 4, 5, 6}  

# Intersection: intersection() -> returns common elements 
# A.intersection(B)   # {3, 4}

# Difference: difference() -> elements present in first set but not in second. 
# A.difference(B)    # {1, 2}
# B.difference(A)  # {5, 6}
# Difference operation is order dependent. 

# Symmetric Difference: symmetric_difference() -> Elements of both sets which are not common. 
# A.symmetric_difference(B)      # {1, 2, 5, 6}

# Shortcut operators: 
# Method                      Operator 
# A.union(B)                  A | B
# A.intersection(B)           A & B
# A.difference(B)             A - B 
# A.symmetric_difference(B)   A ^ B

# A = {1, 2, 3, 4, 5}
# B = {2, 3, 4}

# Subset = issubset() -> if all the elements of B are present in A, then B is a subset of A. 
# print(B.issubset(A))   # True 

# Superset = issuperset() -> if A contains all the elements of B, then A is the superset of B. 
# print(A.issuperset(B))    # True 

# Disjoint sets = isdijoint() -> if two sets does not contain any common elements, then they are disjoint. 
# X = {1, 2, 3}
# Y = {4, 5, 6}
# print(X.isdisjoint(Y))   # True

# X = {1, 2, 3}
# Y = {3, 4, 5}
# print(X.isdisjoint(Y))   # False (3 is common in both the sets.)

# Concept Practice 
# A = {10, 20, 30, 40, 50}
# B = {20, 30}
# C = {60, 70}
# result_1 = B.issubset(A)   # True
# result_2 = A.issuperset(B)  # True
# result_3 = A.isdisjoint(C)  # True 
# result_4 = C.issubset(A)    # False

# Frozen set -> ( frozenset ) -> This is immutable set in python. 
# Creating a frozen set. 
# numbers = frozenset([10, 20, 30, 40])
# print(numbers)    # {40, 10, 20, 30}
# We cannot imply changes in it. 
# numbers = frozenset([10, 20, 30])
# numbers.add(40)    
# print(numbers)   # it raises AttributeError

# Set vs Frozenset
# Feature         set   frozenset 
# Mutable         Yes   No
# Add Elements    Yes   No 
# Remove Elements Yes   No 
# Union           Yes   Yes 
# Intersection    Yes   Yes 
# Hashable        No    Yes 

# Important : we can use Frozenset as a dictionary key or as a element of another set because it is hashable. 
# Example 
# a = frozenset([1, 2, 3])
# b = frozenset([4, 5, 6])
# c = {a, b}
# print(c)     # Here a and b are the elements of an outer set. 

# Set comprehension -> it is used for creating new set from existing iterables. 
# new_set = {expression for item in iterable}

# Example 1: -> generating squares 
# numbers = [1, 2, 3, 4, 5]
# squares = {x**2 for x in numbers}
# print(squares)    # {1, 4, 9, 16, 25}

# Example 2: -> Filtering Even numbers 
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# even = {x for x in numbers if x % 2 == 0}
# print(even)   # {2, 4, 6, 8}

# Example 3: -> Duplicate Removal 
# numbers = [1, 2, 2, 3, 3, 4, 4, 5]
# unique = {x for x in numbers}
# print(unique)   # {1, 2, 3, 4, 5}

# List vs Set Comprehension 
# List Comprehension               Set Comprehension 
# [x for x in data]                {x for x in data} 
# Duplicates allowed               Duplicates removed 
# Ordered                          Unordered
# List Return                      Set Return 

# # Practice 
# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 2, 4, 6]
# new_set = {x for x in numbers if x % 2 == 0}
# print(new_set) # {2, 4, 6, 8, 10}
# squared_set = {x**2 for x in numbers}
# print(squared_set)   # {64, 4, 36, 100, 9, 16, 49, 81, 25}
# remove_duplicate = {x for x in numbers}
# print(remove_duplicate)   # {2, 3, 4, 5, 6, 7, 8, 9, 10}

# if we perform all three operation in a single go then : 
# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 2, 4, 6]
# result = {x**2 for x in numbers if x % 2 == 0}
# print(result)   # {64, 100, 4, 36, 16}

# Set copying -> copying also happens in sets as list. 
# a = {10, 20, 30}
# b = a 
# b.add(40)
# print(a)     # {10, 20, 30, 40}
# a and b are referring to same object. 

# copy() method: 
# a = {10, 20, 30}
# b = a.copy() 
# b.add(40) 
# print(a)   # {10, 20, 30}
# print(b)   # {10, 20, 30, 40}
# Now Both a and b are independent sets. 

# Deep copy -> mutable elements are not allowed inside sets. 
# Mutable elements are not allowed inside sets. Therefore, the complexity of shallow and deep copying, as seen with nested mutable structures like lists, does not arise here.

# # Practice: 
# A = {1, 2, 3, 4}
# B = A.copy()     # {1, 2, 3, 4} 
# C = A            # A and C points to same set 
# B.add(5)         # {1, 2, 3, 4, 5}
# C.add(6)         # {1, 2, 3, 4, 6}
# print(A)         # {1, 2, 3, 4, 6}
# print(B)         # {1, 2, 3, 4, 5}
# print(C)         # {1, 2, 3, 4, 6}

# intersection_update() -> keep common elements and modifies original set. 
# A = {1, 2, 3, 4}
# B = {3, 4, 5, 6}
# A.intersection_update(B)
# print(A)    # {3, 4}

# difference_update() -> it removes elements present in other set from original set. 
# A = {1, 2, 3, 4}
# B = {3, 4}
# A.difference_update(B) 
# print(A)   # {1, 2}

# symmetric_difference_update() -> keep non-common elements after removing common elements 
# A = {1, 2, 3}
# B = {3, 4, 5}
# A.symmetric_difference_update(B) 
# print(A)   # {1, 2, 4, 5}

# A Comparison: 
# Method                          Original Set Modify()    Return 
# intersection()                  No                       New Set 
# intersection_update()           Yes                      None 
# difference()                    No                       New Set 
# difference_update()             Yes                      None 
# symmetric_difference()          No                       New Set 
# symmetrci_difference_update()   Yes                      None

# Practice: 
# A = {10, 20, 30, 40, 50}
# B = {30, 40, 60, 70}
# A.intersection_update(B)
# print(A)
# B.difference_update(A)
# print(B) 

# Iterating over Sets -> iterable means accessing elements ony by one in collection. 
# Using for loop 
# numbers = {10, 20, 30, 40, 50}
# for x in numbers:
    # print(x)   # it prints each element. but order is not fixed because sets are unordered. 

# filtering using loops 
# numbers = {10, 15, 20, 25, 30, 35}
# for x in numbers: 
#     if x % 2 == 0:
#         print(x)   # it prints only even numbers. 

# Set comprehension with conditions 
# numbers = {10, 15, 20, 25, 30, 35}
# even = {x for x in numbers if x % 2 == 0}
# print(even) 

# numbers = {10, 20, 30}
# for index, value in enumerate(numbers):
#     print(index, value)  
# Here, enumerate() gives index and value while iteration but iteration order of set is not guranteed. that's why index value mapping is not fixed. 

# Programming Practice 
# numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# Convert list into set 
# new_set = set(numbers) 
# Calculate sum 
# sum_set = sum(new_set)
# Initialize counters 
# even_count = 0
# odd_count = 0 
# Iterate through set 
# for x in new_set: 
#     if x % 2 == 0:
#         even_count += 1 
#     else:
#         odd_count += 1
# Display results -> 
# print("Unique elements: ", new_set)
# print("Sum of unique elements: ", sum_set) 
# print("Even numbers count: ", even_count)
# print("Odd numbers count: ", odd_count)