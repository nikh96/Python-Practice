# Problem -> Students marks processing 

# def student_marks(mark_list):
#     for x in mark_list:
#         if (x < 50):
#             mark_list.remove(x)
#     mark_list.sort()
#     return mark_list         

# len_marks = int(input("Enter the no. of students: "))
# marks = []
# for i in range(len_marks):
#     n = int(input("Enter mark: "))
#     marks.append(n)

# result = student_marks(marks)
# print("Highest marks: ", max(result))
# print("Lowest marks: ", min(result))
# print("Final List: ", result)

# average = sum(result) / len(result)
# print("Average Remaining: ", average)

# The Above code is written by me. Following are the bugs in my code: 
# 1. when I'm removing elements during iteration then indexes shifts. By this there is chance of elements skipped. 
# 2. I'm not handling empty list. What if all students fail. 
# 3. max() and min() does not work in empty list. 
# 4. if result is empty then average returns ZeroDivisionError 
# 5. before calculating Average we have to calculate whether list is non-emtpy. 

# Correct Code : 
def student_marks(mark_list):
    result = [x for x in mark_list if x >= 50]
    result.sort()
    return result 

len_marks = int(input("Enter the no. of students: "))
marks = []
for i in range(len_marks):
    n = int(input("Enter mark: "))
    marks.append(n) 

result = student_marks(marks)
print("Final List: ", result)

if (len(result) > 0):
    print("Highest Marks: ", max(result))
    print("Lowest Marks: ", min(result))
    average = sum(result) / len(result)
    print("Average Remaining: ", average)
else:
    print("No Students Passed")
    print("Highest Marks : N/A")
    print("Lowest Marks : N/A")
    print("Average Remaining : N/A")