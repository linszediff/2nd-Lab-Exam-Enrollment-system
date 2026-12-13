# Task 5: Class report (15 points)
#
# Combine your work from Tasks 2 and 3 into one program. Copy and paste the functions you need
# from your own earlier files (letter_grade and format_name are a good start).
#
# Input (use input()):
#     line 1:      the number of students, N
#     next N lines: a student in this shape:   last, first;score1,score2,score3
#                   (the name can have messy spaces and capitals, the scores are whole numbers,
#                   and a student can have any number of scores)
#
# Example input:
#     3
#     lim, ana;90,95,100
#     cruz, ben;80,85,90
#       dela CRUZ,  juan  carlo ;70,75,80
#
# Output, in this order:
#   1. One line per student, best average first (equal averages: names A to Z):
#          <rank>. <Last, First> | <average with 2 decimals> | <letter grade>
#      The average is rounded to 2 decimals BEFORE ranking and grading.
#      Equal averages share the same rank, and the next rank skips ahead: 1, 1, 3.
#      Names are cleaned with format_name from Task 2. Letter grades work as in Task 2.
#   2. A line with exactly three dashes:   ---
#   3. Class average (the average of the students' averages, rounded to 2 decimals):
#          Class average: 82.50
#   4. The top student (the first line of the table):
#          Highest: Lim, Ana (95.00)
#   5. A student passes with an average of 60.00 or more:
#          Passed: 3 Failed: 1
#
# RULE: never put text inside input(). The tests type the answers for you and compare your printed lines.

# TODO: write your program below
def format_name(name):
    last, first = name.split(",")

    last = last.strip().title()
    first = first.strip().title()

    return last + ", " + first


def letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


N = int(input())

students = []

for i in range(N):
    line = input()

    name, scores = line.split(",")

    name = format_name(name)

    scores = [int(score) for score in scores.split(";")]

    average = sum(scores) / len(scores)

    grade = letter_grade(average)

    students.append({
        "name": name,
        "average": average,
        "grade": grade
    })


students.sort(key=lambda student: (student["average"], student["name"]))


rank = 1
previous_average = None

for i, student in enumerate(students):
    if student["average"] == previous_average:
        rank = i

    print(f"{rank}. {student['name']} | {student['average']:.2f} | {student['grade']}")

    previous_average = student["average"]


print("---")

class_average = sum(student["average"] for student in students) / N

print(f"Class average: {class_average:.2f}")

highest = students[-1]

print(f"Highest: {highest['name']} ({highest['average']:.2f})")

passed = sum(1 for student in students if student["average"] > 60)

failed = N - passed

print(f"Passed: {passed} Failed: {failed}")