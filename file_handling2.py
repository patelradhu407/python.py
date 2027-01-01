# 1. Read a file and display its contents


print("\n1. READ FILE")

with open("sample.txt", "w") as file:
    file.write("Hello Python\nWelcome to File Handling\n")

with open("sample.txt", "r") as file:
    print(file.read())


# 2. Count the number of lines in a file

print("\n2. COUNT NUMBER OF LINES")

with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("Total Lines:", len(lines))


# 3. Count how many times each word appears


print("\n3. COUNT WORD FREQUENCY")

text = "python is easy python is powerful"

words = text.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word, count in word_count.items():
    print(word, ":", count)


# 4. Write 5 user-entered sentences to a file

print("\n4. WRITE 5 SENTENCES")

with open("sentences.txt", "w") as file:
    for i in range(5):
        sentence = input("Enter sentence: ")
        file.write(sentence + "\n")

print("5 Sentences Written Successfully!")


# 5. Append a list of strings to an existing file

print("\n5. APPEND STRINGS")

data = ["Apple\n", "Mango\n", "Banana\n"]

with open("fruits.txt", "a") as file:
    file.writelines(data)

print("Data Appended Successfully!")


# 6. Print only lines containing a specific word

print("\n6. SEARCH SPECIFIC WORD")

with open("sample.txt", "r") as file:
    search_word = "Python"

    for line in file:
        if search_word.lower() in line.lower():
            print(line.strip())


# 7. Replace a specific word in a file

print("\n7. REPLACE WORD")

with open("replace.txt", "w") as file:
    file.write("I like Java. Java is easy.")

with open("replace.txt", "r") as file:
    content = file.read()

content = content.replace("Java", "Python")

with open("replace.txt", "w") as file:
    file.write(content)

print("Word Replaced Successfully!")
print(content)


# 8. Merge two text files into a third file


print("\n8. MERGE TWO FILES")

with open("file1.txt", "w") as file:
    file.write("This is File One.\n")

with open("file2.txt", "w") as file:
    file.write("This is File Two.\n")

with open("file1.txt", "r") as f1:
    data1 = f1.read()

with open("file2.txt", "r") as f2:
    data2 = f2.read()

with open("merged.txt", "w") as f3:
    f3.write(data1 + data2)

print("Files Merged Successfully!")


# 9. Read CSV file and display formatted content

print("\n9. READ CSV FILE")

import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Marks"])
    writer.writerow([1, "Radhika", 85])
    writer.writerow([2, "Suhani", 90])
    writer.writerow([3, "Priya", 80])

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print("{:<10} {:<15} {:<10}".format(*row))




# 10. Backup a file by copying its contents


print("\n10. BACKUP FILE")

with open("original.txt", "w") as file:
    file.write("This is my original file.")

with open("original.txt", "r") as source:
    content = source.read()

with open("backup.txt", "w") as backup:
    backup.write(content)

print("Backup Created Successfully!")

