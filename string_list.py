
# PYTHON STRING PROGRAMS

# Q1. Take a string input and print its length.
print("\nQ1. String Length")
text = input("Enter a string: ")
print("Length =", len(text))


# Q2. Convert a sentence to lowercase.
print("\nQ2. Convert to Lowercase")
sentence = input("Enter a sentence: ")
print("Lowercase =", sentence.lower())


# Q3. Replace spaces with underscores in a string.
print("\nQ3. Replace Spaces with Underscores")
text = input("Enter a string: ")
print("Result =", text.replace(" ", "_"))


# Q4. Extract the first and last character of a string.
print("\nQ4. First and Last Character")
text = input("Enter a string: ")
print("First Character =", text[0])
print("Last Character =", text[-1])


# Q5. Reverse a string using slicing.
print("\nQ5. Reverse a String")
text = input("Enter a string: ")
print("Reverse =", text[::-1])


# Q6. Count how many times a letter appears in a string.
print("\nQ6. Count a Letter")
text = input("Enter a string: ")
letter = input("Enter a letter: ")
print("Count =", text.count(letter))


# Q7. Check if a word is present in a sentence.
print("\nQ7. Check Word")
sentence = input("Enter a sentence: ")
word = input("Enter a word: ")
if word in sentence:
    print("Word is present")
else:
    print("Word is not present")


# Q8. Take name and age and print using f-string formatting.
print("\nQ8. F-String Formatting")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"My name is {name} and my age is {age}.")


# Q9. Remove extra spaces from the start and end of a string.
print("\nQ9. Remove Extra Spaces")
text = input("Enter a string: ")
print("Result =", text.strip())


# Q10. Join a list of words with - between them.
print("\nQ10. Join Words")
words = ["Python", "is", "easy"]
result = "-".join(words)
print("Result =", result)



# PYTHON LIST PROGRAMS


# Q11. Create a list of 5 favorite movies.
print("\nQ11. Favorite Movies")
movies = ["3 Idiots", "Dangal", "Pathaan", "KGF", "Jawan"]
print("Movies =", movies)


# Q12. Add a new movie to the list.
print("\nQ12. Add a New Movie")
movies.append("Chhichhore")
print("Updated Movies =", movies)


# Q13. Remove the first movie from the list.
print("\nQ13. Remove First Movie")
movies.pop(0)
print("Updated Movies =", movies)


# Q14. Sort a list of numbers in ascending order.
print("\nQ14. Sort Numbers")
numbers = [50, 10, 40, 20, 30]
numbers.sort()
print("Ascending Order =", numbers)


# Q15. Reverse a list.
print("\nQ15. Reverse a List")
numbers = [10, 20, 30, 40, 50]
numbers.reverse()
print("Reversed List =", numbers)


# Q16. Find the largest number in a list.
print("\nQ16. Largest Number")
numbers = [10, 50, 30, 80, 20]
print("Largest Number =", max(numbers))


# Q17. Merge two lists into one.
print("\nQ17. Merge Two Lists")
list1 = [10, 20, 30]
list2 = [40, 50, 60]
result = list1 + list2
print("Merged List =", result)


# Q18. Access the last element without using index number.
print("\nQ18. Last Element")
numbers = [10, 20, 30, 40, 50]
print("Last Element =", numbers[-1])


# Q19. Create a nested list and access a specific inner element.
print("\nQ19. Nested List")
nested_list = [[10, 20], [30, 40], [50, 60]]
print("Specific Element =", nested_list[1][0])


# Q20. Count how many times an element appears in a list.
print("\nQ20. Count Element")
numbers = [10, 20, 10, 30, 10, 40]
print("Count of 10 =", numbers.count(10))