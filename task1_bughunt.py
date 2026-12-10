# Task 1: Bug hunt (10 points)
#
# class_stats(scores) must return three things for a list of scores:
#     (highest, lowest, average)
# The average is rounded to 2 decimals. Example: class_stats([70, 80, 90]) gives (90, 70, 80.0).
#
# The function below was written by a tired classmate and it gives wrong answers.
# There are THREE or more mistakes. Run the tests, find them all, and fix them.
# Keep the function name and its parameter. Do not call input() in this file.
#
# Your commit message must say what the bugs were (example: "Fix class_stats bugs: ...").

def class_stats(scores):
    highest = scores[0]
    lowest = scores[0]
    total = 0
    for i in range(len(scores)):
        if scores[i] > highest:
            highest = scores[i]           
        if scores[i] < lowest:
            lowest = scores[i]
        total = total + scores[i]
    average = round(total / len(scores), 2)
    return highest, lowest, average

print(class_stats([70, 80, 90]))