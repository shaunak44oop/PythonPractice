# Problem 1: Frequency of Characters
# ------------------------------------------------
# Write a program to count frequency of each character in a string.
# Example: "dictionary practice" -> {'d':1, 'i':2, ... }

text = input("Enter a string: ")
char_freq = {}

# TODO: Write logic to count frequency using dictionary.


# Problem 2: Grouping Students by Grade
# ------------------------------------------------
# Build a dictionary where key=grade, value=list of student names.

students = [
    ('John', 'A'),
    ('Alice', 'B'),
    ('Bob', 'A'),
    ('Emma', 'C'),
    ('David', 'B'),
    ('Sophie', 'A')
]

grade_groups = {}

# TODO: Write logic to group students by grade.


# Problem 3: Merge Two Dictionaries with Sum of Values
# ------------------------------------------------
# Merge sales1 and sales2 by adding values for matching keys.

sales1 = {'pen': 10, 'pencil': 5, 'eraser': 8}
sales2 = {'pencil': 7, 'eraser': 2, 'sharpener': 3}
merged_sales = {}

# TODO: Merge dictionaries and add values for common keys.


# Problem 4: Sort Dictionary by Values
# ------------------------------------------------
# Sort marks dictionary by values in descending order.

marks = {'John': 85, 'Alice': 92, 'Bob': 78, 'Emma': 88}

# TODO: Sort dictionary and print sorted result.


# Problem 5: Filter Dictionary based on Condition
# ------------------------------------------------
# Filter employees whose salary > 40000.

salaries = {'John': 25000, 'Alice': 50000, 'Bob': 40000, 'Emma': 60000}
filtered_salaries = {}

# TODO: Create filtered dictionary.


# Problem 6: Product Inventory - Nested Dictionary
# ------------------------------------------------
# Calculate total value for each product and total inventory value.

inventory = {
    'apple': {'price': 50, 'stock': 20},
    'banana': {'price': 10, 'stock': 100},
    'mango': {'price': 60, 'stock': 50}
}

# TODO: Calculate product total values and total inventory value.


# Problem 7: Combine Two Lists into Dictionary
# ------------------------------------------------
# Combine keys and values lists into dictionary.

keys = ['name', 'age', 'city']
values = ['John', 25, 'Delhi']

# TODO: Combine lists into dictionary.


# Problem 8: Count Vowels Using Dictionary
# ------------------------------------------------
# Count number of occurrences of each vowel.

text = input("Enter text: ")
vowel_count = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

# TODO: Write logic to count vowels.


# Problem 9: Dictionary with Default Values (Using defaultdict)
# ------------------------------------------------
# Create dictionary with person name as key and list of cities as value.

from collections import defaultdict

visits = [
    ('John', 'Delhi'),
    ('Alice', 'Mumbai'),
    ('John', 'Chennai'),
    ('Alice', 'Pune'),
    ('Bob', 'Kolkata')
]

visit_dict = defaultdict(list)

# TODO: Group cities for each person.


# Problem 10: Invert Nested Dictionary
# ------------------------------------------------
# Convert student-course nested dictionary into course-student format.

data = {
    'John': {'Math': 90, 'Science': 80},
    'Alice': {'Math': 95, 'Science': 85}
}

inverted_data = {}

# TODO: Invert nested dictionary.
