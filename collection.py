# 1. Counter -- Frequency counting 
# Counter kisi iterable mein har element kitni baar aaya, ye count karta hai. 

# from collections import Counter 
# data = ["apple", "banana", "apple", "orange", "banana", "apple"]
# count = Counter(data) 
# print(count)
# print(count["apple"])
# print(count.most_common(2))
# we can count character frequency in string. 

# from collections import Counter 
# text = "programming"
# frequency = Counter(text) 

# print(frequency)

# 2. defaultdict => Automatic default values 
# Normal dictionary me missing keys access karne par KeyError aata hai. defaultdict automatically default value create karta hai. 

# from collections import defaultdict 
# marks = defaultdict(int)
# marks["Aman"] += 10
# marks["Riya"] += 20
# marks["Aman"] += 5 
# print(dict(marks))

# int ka default value 0 hota hai. isi tarah list use karne par default empty list milti hai. 

# 3. deque -> Double ended queue 
# deque mein dono ends se elements efficiently add aur remove kar sakte hain. 

# from collections import deque 
# data = deque([10, 20, 30])
# data.append(40)     # Right side add 
# print(data)
# data.appendleft(5)  # Left side add 
# print(data)
# data.pop()          # Right Side remove 
# print(data)
# data.popleft()      # Left side remove 
# print(data)

# Important methods => append(), appendleft(), pop(), popleft(), rotate()

# 4. namedtuple -> Named fields wala tuple 
# Normal tuple mein value access karne ke liye index use karte hain. namedtuple main field names se access kar sakte hain. 

from collections import namedtuple 
Student = namedtuple("Student", ["name", "age", "marks"])

s1 = Student("Aman", 20, 85)
print(s1.name)
print(s1.age)
print(s1.marks)

# namedtuple immutable hota hai Normal tuple ki tarah. 

# Quick Revision 
# Collection           Main Purpose 
# Counter              Frequency Counting 
# defaultdict          Automatic default values 
# deque                Both ends se insertion / removal 
# namedtuple           Named Fields wala immutable tuple 

