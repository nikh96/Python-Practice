print()
print("=" * 10 + " Formatted Printing " + "=" * 10, "\n")

name = "Nikhil"
age = 20
course = "Data Science"
marks = 87.4567

print("Output:")
print("=" * 50)
print("STUDENT INFORMATION")
print("=" * 50)
print(f"Name       : {name}")
print(f"Age        : {age}")
print(f"Course     : {course}")
print(f"Marks      : {marks:.2f}", "\n")

print("=" * 10 + " Dictionary Data Processing " + "=" * 10, "\n")

products = {
    "Laptop": 55000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Monitor": 12000,
    "Headphones": 2500
}

# Printing Product and their Prices. 
print("=" * 10 + " Product and Prices " + "=" * 10)
print(f"{"Product":<12} {"Price":<12}")
for product, price in products.items():
    print(f"{product:<12} {price:<12}")
print()

# Calculating Total Inventory Value
total = 0
for product, price in products.items():
    total += price
print("Total Inventory Value :", total, "\n")

# Finding Most expensive and cheap Product:
expensive = max(products, key=products.get)
cheap = min(products, key=products.get)
print("Most Expensive Product is :", expensive)
print("Cheapest Product is :", cheap, "\n")

new_dict_above_2000 = {
    key: value 
    for key, value in products.items()
    if value > 2000
}
print("Product over 2000 :", new_dict_above_2000, "\n")

discounted_dict = {
    key: value * 0.90
    for key, value in products.items()
}
print("Discount after 10% :", discounted_dict, "\n")
