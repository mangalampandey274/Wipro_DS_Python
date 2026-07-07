students = {}
n = int(input("Enter the number of students: "))
for i in range(n):
    name = input("Enter student name: ")
    marks = []

    print("Enter marks in Math, Physics and Chemistry:")
    for j in range(3):
        mark = float(input())
        marks.append(mark)

    students[name] = marks
name = input("Enter a name: ")
marks = students[name]
average = sum(marks) / len(marks)
print("Average percentage mark:", average)