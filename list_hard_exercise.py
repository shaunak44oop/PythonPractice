# Problem 1: Emergency Contact Update
# ------------------------------------------------------------
# You are managing an emergency contact list. The latest contact must always be at the beginning.
# Given a list of contacts, insert a new contact "Dr. Rao" at the front.

contacts = ['Police', 'Fire Brigade', 'Ambulance']

# TODO: Add 'Dr. Rao' at the beginning of the list

# print(contacts)  # Expected: ['Dr. Rao', 'Police', 'Fire Brigade', 'Ambulance']


# Problem 2: Airport Flight Queue
# ------------------------------------------------------------
# At an airport gate, flights are scheduled. One flight is canceled, and another is added at the end.
# Remove 'AI-203' and add 'UK-998' at the end.

flights = ['AI-101', 'AI-203', 'EK-420', 'BA-112']

# TODO: Remove 'AI-203'
# TODO: Add 'UK-998' at the end

# print(flights)


# Problem 3: Top 3 Students
# ------------------------------------------------------------
# A list of student scores is provided. Identify the top 3 scores without modifying the original list.

scores = [88, 92, 79, 93, 85, 91]

# TODO: Copy the list
# TODO: Sort it and extract top 3

# print("Top 3:", top3)


# Problem 4: Theater Seat Reservation
# ------------------------------------------------------------
# In a row of seats, each index represents a seat. If a person cancels, the seat becomes 0.
# Cancel the 3rd and 5th reservation.

seats = [1, 1, 1, 1, 1, 1]  # All reserved initially

# TODO: Mark seat index 2 and 4 as 0

# print(seats)  # Expected: [1, 1, 0, 1, 0, 1]


# Problem 5: Undo Feature in Editor
# ------------------------------------------------------------
# Each user action is pushed to the undo stack. Undo the last two actions.

actions = ['type A', 'type B', 'delete C', 'paste D', 'save']

# TODO: Remove and print last two actions (LIFO)

# print("Undo 1:", undo1)
# print("Undo 2:", undo2)
# print("Remaining Actions:", actions)


# Problem 6: Playlist Management
# ------------------------------------------------------------
# Merge two playlists, remove any duplicate songs, and sort alphabetically.

playlist1 = ['songA', 'songB', 'songC']
playlist2 = ['songC', 'songD', 'songE']

# TODO: Merge, remove duplicates, and sort

# print("Final Playlist:", final_playlist)


# Problem 7: Temperature Filter
# ------------------------------------------------------------
# From a list of temperatures, create a new list of only those below 25°C.

temperatures = [30.5, 22.1, 19.8, 25.0, 27.3, 21.2]

# TODO: Use list comprehension to filter temps < 25

# print("Cool Temperatures:", cool_temps)


# Problem 8: Find the Second Largest
# ------------------------------------------------------------
# Given a list of integers, find the second largest number (no sorting allowed).

numbers = [15, 42, 7, 31, 42, 28]

# TODO: Find second largest number manually

# print("Second Largest:", second_largest)


# Problem 9: Nested Classroom Groups
# ------------------------------------------------------------
# A school has 3 classrooms, each with a list of students. Add a new student "Riya" to class 2.

school = [
    ['Amit', 'Neha'],         # Class 1
    ['Rohan', 'Sneha'],       # Class 2
    ['Arjun', 'Meera']        # Class 3
]

# TODO: Append 'Riya' to Class 2

# print("Updated School:", school)


# Problem 10: Remove Every Second Item
# ------------------------------------------------------------
# Remove every second item from the list starting from index 1.

items = ['pen', 'pencil', 'eraser', 'sharpener', 'scale', 'compass']

# TODO: Remove items at index 1, 3, 5 ...

# print("Filtered List:", items)  # Expected: ['pen', 'eraser', 'scale']
