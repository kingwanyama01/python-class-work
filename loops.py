# For Loop
numbers = range(0,11)
for x in numbers:
    print(x)
    if x % 2 == 0:
        print("I found a number divisible by 2")

majina = ["Cynthia","James","Andrew","Felix","Simon"]
for jina in majina:
    print(jina)

marks = [89, 65,78,45,75,34,56,87,23,45,63]
# This is list comprehension
filtered_marks = [mark for mark in marks if mark >=80]

# for mark in marks:
#     if mark >= 80:
#         filtered_marks.append(mark)

for filtered_mark in filtered_marks:
    print(filtered_mark)

# While Loop
counter = 20
while counter <= 30:
    print(counter)
    counter += 1

timer = 5
while timer >=0:
    print(f"Count down at {timer}")
    timer -= 1
print("Timer stopped")

# Nested loops
madarasa = ["Class Red", "Class Yellow", "Class Green", "Class Purple"]
students = ["Willis", "Cynthia", "James", "Andrew"]

for xyz in madarasa:
    for mwanafunzi in students:
        print(f"{mwanafunzi} is in {xyz}")


# Given the following datastructures
students_marks = {
    "Jane":{"maths": 90, "eng":98, "geo":87, "phyc":89},
    "Mary":{"maths": 56, "eng":76, "geo":85, "phyc":34},
    "Willis":{"maths": 90, "eng":88, "geo":95, "phyc":98},
    "Angel":{"maths": 45, "eng":67, "geo":89, "phyc":98},
}
students = ["Jane", "Mary", "Willis", "Angel"]
# For each student, print their student name,  subjects' name and score respectively

for student_name in students:
    for subject_name, subject_marks in students_marks[student_name].items():
        print(f"{student_name} , {subject_name} , {subject_marks}")



