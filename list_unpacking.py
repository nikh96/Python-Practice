# List Unpacking -> assigning elements into multiple variables of list. 

# numbers = [10, 20, 30]
# a, b, c = numbers 
# print(a)   # 10
# print(b)   # 20
# print(c)   # 30 

# Python automatically assign corresponding values. 
# Important Rule -> Quantity should be equal of variables and elements. 
# a, b = [10, 20, 30]   -> it will gives ValueError 

# Extended Unpacking(*) -> is of asterisk(*) is for capturing multiple elements. 
# numbers = [10, 20, 30, 40, 50]
# a, *b, c = numbers 
# print(a)    # 10
# print(b)    # [20, 30, 40]
# print(c)    # 50

# a -> First Element 
# b -> list of middle Elements. 
# c -> Last Element 

# numbers = [1, 2, 3, 4, 5, 6, 7]
# a, *b, c = numbers 
# print(a)     # 1 
# print(b)     # [2, 3, 4, 5, 6]
# print(c)     # 7 
# print(type(b))  # List 

# *b always creates a list regardless of its elements. 

# # Advanced unpacking concept. 
# numbers = [1, 2, 3, 4, 5]
# *a, b = numbers 
# print(a)    # [1, 2, 3, 4]
# print(b)    # 5

# numbers = [1, 2, 3, 4, 5]
# a, *b = numbers 
# print(a)    # 1 
# print(b)    # [2, 3, 4, 5]

# Nested List 
# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]    # 2D list
# print(matrix[0])     # [1, 2, 3]
# print(matrix[0][1])  # 2 
# print(matrix[2][0])  # 7

# matrix[0] -> First Row. 
# matrix[0][1] -> Second element of first row. 
# matrix[2][0] -> First Element of third row. 

# matrix = [[1, 2, 3], [4, 5, 6]]
# matrix[1][2] = 100 
# print(matrix)  # [[1, 2, 3], [4, 5, 100]]

# matrix = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
# matrix[0][1] = 200
# matrix[2].append(100)
# print(matrix)   # [[10, 200, 30], [40, 50, 60], [70, 80, 90, 100]]
# print(matrix[1][2])   # 60
# print(matrix[2])    # [70, 80, 90, 100]

# Nested Lists - Traversal Using loops 
# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# for row in matrix: 
#     for element in row: 
        # print(element)    
# Output :- 
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

# Outer loop access each row. 
# inner loop access element of that row. 

# same work using Nest Loop Comrehension
# result = [element for row in matrix for element in row]
# print(result)

# matrix = [
#     [2, 4, 6],
#     [8, 10, 12],
#     [14, 16, 18]
# ]
# total = 0
# for row in matrix:
#     for num in row:
#         if num % 4 == 0:
#             total += num 
# print(total)       # 40

# Nested List Copying 
# a = [[1, 2], [3, 4]]
# b = a.copy()
# print(a)     # [[100, 2], [3, 4]]
# print(b)     # [[100, 2], [3, 4]]

# Outer list is copied but inner list is shared. 

# if you want independent nested copy then -> 
# import copy 
# a = [[1, 2], [3, 4]]
# b = copy.deepcopy(a)
# b[0][0] = 100 
# print(a)   # [[1, 2], [3, 4]]
# print(b)   # [[100, 2], [3, 4]]

# a = [[10, 20], [30, 40]]
# b = a.copy()     # [[10, 20], [30, 40]]
# c = a            # [[10, 20], 30, 40]]
# b[1].append(50)  # [[10, 20], [30, 40, 50]]
# c[0].append(60)  # [[10, 20, 60], [30, 40, 50]]
# print(a)         # [[10, 20, 60], [30, 40, 50]]
# print(b)         # [[10, 20, 60], [30, 40, 50]]
# print(c)         # [[10, 20, 60], [30, 40, 50]]
# print(a is b)    # False 
# print(a is c)    # True 

