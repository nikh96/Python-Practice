# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result = [x ** 2 for x in numbers if x % 2 == 0]
# print(result)    # [4, 16, 36, 64, 100]

# Nested List comprehension
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# result = [num for row in matrix for num in row if num % 2 != 0]
# print(result)  # [1, 3, 5, 7, 9]

# normal for loop for above code 
# result = []
# for row in matrix: 
#   for num in row:
#       if num % 2 != 0:
#           result.append(num)
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# result = [
#     x * 2 if x % 2 == 0 else x * 3
#     for x in numbers 
# ]
# print(result)  # [3, 4, 9, 8, 15, 12]

# [x for x in numbers if x > 2] -> filtering 
# [x if x > 2 else 0 for x in numbers] -> Conditional Transformation.