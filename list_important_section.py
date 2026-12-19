# numbers = [10, 20, 30, 40, 50]
# print(len(numbers))    # 5
# print(sum(numbers))    # 150
# print(max(numbers))    # 50
# print(min(numbers))    # 10 

# len() -> Count of Elements 
# sum() -> Sum of Elements 
# max() -> Maximum Value 
# min() -> Minimum Value 
# any() and all() -> returns boolean result 

# any() -> atleast one condition have to be true. 
# numbers = [1, 3, 5, 8]
# print(any(x % 2 == 0 for x in numbers))    # True 

# all() -> all conditions have to be true. 
# numbers = [2, 4, 6, 8]
# print(all(x % 2 == 0 for x in numbers))    # True 

# numbers = [2, 4, 6, 7, 8, 10]
# print(len(numbers)) # 6
# print(sum(numbers)) # 37
# print(any(x % 2 != 0 for x in numbers))  # True
# print(all(x > 0 for x in numbers))       # True
# print(all(x % 2 == 0 for x in numbers))  # False

# Sorting with key 
# sort() and sorted() uses key parameter with itself. the purpose if this is deciding the basis of sorting. 

# Example 1 -> sorting of strings on the basis of length. 
# words = ["apple", "kiwi", "banana", "fig"]
# words.sort(key=len)
# print(words)     # ["fig", "kiwi", "apple", "banana"]
# key=len means sorting of strings on the basis of its length. 

# Example 2 -> sorting on the basis of absolute value. 
# numbers = [-5, 2, -1, 8, -3]
# result = sorted(numbers, key=abs)
# print(result)   # [-1, 2, -3, -5, 8]

# words = ["python", "AI", "programming", "code", "data"]
# result = sorted(words, key=len)
# print(result)    # ["AI", "code", "data", "python", "programming"]
# the order of strings is maintained while sorting on the basis of its length if the length of two strings is same. 
# that's why "code" is kept before "data" because that is the order sustained in the original list 'words'.

