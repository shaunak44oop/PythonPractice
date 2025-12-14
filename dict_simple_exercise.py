# # Problem 1: Student Marks Management
# # -------------------------------------------
# # You are given a dictionary where keys are student names and values are their marks.
# # - Print all student names.
# # - Print all marks.
# # - Ask user for a student name and print the marks using get().
# # - If student not found, print "Student not found".
#
students = {'John': 85, 'Alice': 92, 'Bob': 78, 'Emma': 88}
#
# # TODO: Print all student names
# # TODO: Print all marks
# # TODO: Ask user for student name and print marks using get()

for student_name in students.keys():
    print(student_name)

for student_marks in students.values():
    print(student_marks)

name=input("Enter student name: ")
marks=students.get(name)
students[name]=marks
if marks is None:
    print(f"{name} not found")
else:
    print(f"{name}'s marks: {marks}")
#
#
# # Problem 2: Merge Two Dictionaries
# # -------------------------------------------
# # Merge store1 and store2 dictionaries using update() function.
#
store1 = {'apple': 10, 'banana': 5, 'orange': 8}
store2 = {'banana': 7, 'grape': 15, 'mango': 12}
#
# # TODO: Merge store2 into store1
store1.update(store2)
print(f"Merged Dictionary: {store1}")


# Problem 3: Delete Items from Dictionary
# -------------------------------------------
# Remove one employee using pop().
# Remove last inserted employee using popitem().

employees = {101: 'Alice', 102: 'Bob', 103: 'Charlie', 104: 'David'}

# TODO: Use pop() to remove employee 102
# TODO: Use popitem() to remove last inserted item

employees.pop(102)
employees.popitem()
print(employees)


# Problem 4: Word Count from Sentence
# -------------------------------------------
# Take a sentence as input and build a word count dictionary.
# Use get() function to count occurrences.

# Example: Input: "python is easy and python is powerful"
# Output: {'python': 2, 'is': 2, 'easy': 1, 'and': 1, 'powerful': 1}

sentence = input("Enter a sentence: ")
words = sentence.split()
word_count = {}

# TODO: Build word_count dictionary

for word in words:
    word_count[word]=word_count.get(word, 0)+1
print(f"Word count: {word_count}")


# Problem 5: Product Price Lookup using setdefault()
# -------------------------------------------
# Ask user to input product name.
# If product exists, print price.
# If not, add product with price 0 using setdefault().

products = {'milk': 50, 'bread': 30, 'butter': 90}

# TODO: Ask user for product name and apply setdefault()
product_name=input("Enter product name: ")
price = products.setdefault(product_name, 0)
print(f"Price of {product_name}: {price}")

# Problem 6: Nested Dictionary - Student Information
# -------------------------------------------
# Print names of all students.
# Print names of students whose grade is 'A'.

students = {
    101: {'name': 'John', 'age': 20, 'grade': 'A'},
    102: {'name': 'Alice', 'age': 21, 'grade': 'B'},
    103: {'name': 'Bob', 'age': 19, 'grade': 'A'},
}

# TODO: Print all student names
# TODO: Print names of students with grade 'A'
for names in students.values():
    print(names['name'])
print("students with grade A: ")
for info in students.values():
    if info['grade']=='A':
        print(info['name'])


# Problem 7: Dictionary Copy and Clear
# -------------------------------------------
# Make a copy of countries dictionary.
# Clear original dictionary and print both.

countries = {'India': 'Delhi', 'USA': 'Washington', 'UK': 'London'}

# TODO: Make a copy
# TODO: Clear original dictionary
# TODO: Print both dictionaries

countries_copy=countries.copy()
countries.clear()
print("Original: ", countries)
print(f"Copy: {countries_copy}")


# Problem 8: Invert a Dictionary
# -------------------------------------------
# Invert employees dictionary: name -> employee ID

employees = {101: 'Alice', 102: 'Bob', 103: 'Charlie'}
inverted = {}

# TODO: Invert the dictionary

for key,value in employees.items():
    inverted[value]=key
print(f"Inverted dict: {inverted}")


# Problem 9: Dictionary Comprehension - Square Numbers
# -------------------------------------------
# Create dictionary where key is number from 1 to N and value is square of the number.

N = int(input("Enter N: "))
dictionary1 = {}

# TODO: Use dictionary comprehension to create square_dict
for i in range(1, N):
    dictionary1[i]=i*i
print(f"Dictionary: {dictionary1}")



# Problem 10: Iterate Dictionary with items()
# -------------------------------------------
# Iterate salaries dictionary using items() and print each Name and Salary.

salaries = {'Alice': 50000, 'Bob': 60000, 'Charlie': 70000}

# TODO: Iterate and print Name and Salary

for key,value in salaries.items():
    print(f"{key} earns {value}")

