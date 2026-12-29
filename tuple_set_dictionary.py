
# PYTHON TUPLE PROGRAMS


# Q1. Create a tuple with 5 numbers.
print("\nQ1. Create a Tuple")
numbers = (10, 20, 30, 40, 50)
print("Tuple =", numbers)


# Q2. Access the third element in a tuple.
print("\nQ2. Access Third Element")
numbers = (10, 20, 30, 40, 50)
print("Third Element =", numbers[2])


# Q3. Unpack a tuple into separate variables.
print("\nQ3. Tuple Unpacking")
student = ("Radhika", 19, "BCA")
name, age, course = student
print("Name =", name)
print("Age =", age)
print("Course =", course)


# ==================================
# PYTHON SET PROGRAMS
# ==================================

# Q4. Create a set of 5 fruits.
print("\nQ4. Create a Set")
fruits = {"Apple", "Mango", "Banana", "Orange", "Grapes"}
print("Fruits =", fruits)


# Q5. Add a new fruit to the set.
print("\nQ5. Add a Fruit")
fruits = {"Apple", "Mango", "Banana"}
fruits.add("Orange")
print("Updated Set =", fruits)


# Q6. Remove an element from a set.
print("\nQ6. Remove an Element")
fruits = {"Apple", "Mango", "Banana"}
fruits.remove("Mango")
print("Updated Set =", fruits)


# Q7. Find union of two sets.
print("\nQ7. Union of Sets")
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print("Union =", set1.union(set2))


# Q8. Find intersection of two sets.
print("\nQ8. Intersection of Sets")
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print("Intersection =", set1.intersection(set2))


# Q9. Check if one set is subset of another.
print("\nQ9. Check Subset")
set1 = {1, 2}
set2 = {1, 2, 3, 4}
print("Is Subset =", set1.issubset(set2))


# Q10. Convert a list with duplicates into a set.
print("\nQ10. Remove Duplicates")
numbers = [10, 20, 10, 30, 20, 40]
unique_numbers = set(numbers)
print("Original List =", numbers)
print("Set without Duplicates =", unique_numbers)



# PYTHON DICTIONARY PROGRAMS


# Q11. Create a dictionary storing student names and marks.
print("\nQ11. Student Dictionary")
students = {
    "Radhika": 85,
    "Suhani": 90,
    "Priya": 80
}
print("Students =", students)


# Q12. Add a new key-value pair to a dictionary.
print("\nQ12. Add New Key-Value Pair")
students = {"Radhika": 85, "Suhani": 90}
students["Priya"] = 80
print("Updated Dictionary =", students)


# Q13. Delete a key-value pair from a dictionary.
print("\nQ13. Delete Key-Value Pair")
students = {"Radhika": 85, "Suhani": 90, "Priya": 80}
del students["Suhani"]
print("Updated Dictionary =", students)


# Q14. Merge two dictionaries into one.
print("\nQ14. Merge Dictionaries")
dict1 = {"A": 10, "B": 20}
dict2 = {"C": 30, "D": 40}
merged = {**dict1, **dict2}
print("Merged Dictionary =", merged)


# Q15. Check if a key exists in a dictionary.
print("\nQ15. Check Key")
students = {"Radhika": 85, "Suhani": 90}
key = "Radhika"

if key in students:
    print("Key Exists")
else:
    print("Key Does Not Exist")


# Q16. Count word frequency using a dictionary.
print("\nQ16. Word Frequency")
text = "python is easy and python is powerful"
words = text.split()

frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency =", frequency)


# Q17. Find the key with the maximum value.
print("\nQ17. Maximum Value Key")
marks = {"Radhika": 85, "Suhani": 90, "Priya": 80}
max_key = max(marks, key=marks.get)
print("Maximum Marks =", max_key, marks[max_key])


# Q18. Reverse keys and values in a dictionary.
print("\nQ18. Reverse Dictionary")
data = {"A": 1, "B": 2, "C": 3}
reversed_dict = {value: key for key, value in data.items()}
print("Reversed Dictionary =", reversed_dict)


# Q19. Update the value for a specific key.
print("\nQ19. Update Dictionary Value")
students = {"Radhika": 85, "Suhani": 90}
students["Radhika"] = 95
print("Updated Dictionary =", students)


# Q20. Convert a list of tuples into a dictionary.
print("\nQ20. List of Tuples to Dictionary")
data = [("Name", "Radhika"), ("Age", 19), ("Course", "BCA")]
result = dict(data)
print("Dictionary =", result)