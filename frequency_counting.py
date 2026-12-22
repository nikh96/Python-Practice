# What is Frequency Counting 
# numbers = [10, 20, 10, 30, 20, 10, 40, 30, 10]
# We want to find how many times each number repeates in the above list. 
# Output: 
# '''
# {
#     10: 4,
#     20: 2,
#     30: 2,
#     40: 1
# }'''
# That counting of every element how many times it occurred is called frequency counting. 
# Frequency of any element. 

# Key = number 
# Value = frequency of that number 

# Let's Understand Manually 
# Make a empty dictionary 
# numbers = [10, 20, 10, 30, 20, 10]
# frequency = {}

# loop 
# for num in numbers:
#     if num in frequency:
#         frequency[num] += 1
#     else:
#         frequency[num] = 1
# print(frequency)

# get() method -> 
# We can write in a more efficient way for above programme
# for num in numbers:
#     frequency[num] = frequency.get(num, 0) + 1
# print(frequency)

# ======== Word Frequency Counter ======== #
# text = "python is easy and python is powerful"

# we have to find each word's frequency
# words = text.split()  # stores each word separately in a list on the basis of spaces.
# frequency = {}

# for word in words:
#     frequency[word] = frequency.get(word, 0) + 1
# print(frequency)

# ======= Number Frequency ======= #
numbers = [5, 2, 5, 3, 2, 5, 4, 3, 2, 1]
frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1
print("Number Frequency :", frequency, "\n")

# ======= Character Frequency ======= # 
text = "programming"
letter = list(text.replace(" ", ""))
frequency = {}
for char in letter:
    frequency[char] = frequency.get(char, 0) + 1 
print("Character Frequency :", frequency, "\n")

# ======= Product Sales Analysis ======= # 
sales = [
    "Laptop",
    "Mouse",
    "Laptop",
    "Keyboard",
    "Mouse",
    "Laptop",
    "Monitor",
    "Mouse",
    "Keyboard"
]
frequency = {}
for product in sales:
    frequency[product] = frequency.get(product, 0) + 1 
print("Frequency of sales :", frequency)

print("Total sales transactions :", len(sales))

highest_sale = max(frequency, key=frequency.get)
minimum_sale = min(frequency, key=frequency.get)
print("Highest sale :", highest_sale)
print("Minimum sale :", minimum_sale)

new_dict = {}
for key, value in frequency.items():
    if value >= 2:
        new_dict[key] = value 
print(new_dict)
