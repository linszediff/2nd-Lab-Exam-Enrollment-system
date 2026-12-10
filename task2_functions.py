# Task 2: Functions (15 points)
#
# Write the four functions below. Keep the names and the parameters exactly as shown.
# Each function must RETURN its answer (do not print it). Do not call input() in this file.
# If you want to try your functions, put the test code under:   if __name__ == "__main__":
#
# 1. letter_grade(avg)
#      90 or more -> "A", 80 to 89.99 -> "B", 70 to 79.99 -> "C", 60 to 69.99 -> "D", below 60 -> "F"
#
# 2. average(scores, drop_lowest=False)
#      Average of a list of scores, rounded to 2 decimals. An empty list gives 0.0.
#      If drop_lowest is True, leave out ONE lowest score first (but never leave the list empty,
#      so a list with a single score keeps it). Do NOT change the list that was passed in.
#
# 3. format_name(raw)
#      raw looks like "  dela CRUZ,  juan  carlo " (last name, comma, first name).
#      Return "Dela Cruz, Juan Carlo": extra spaces removed, every word in Title Case.
#
# 4. student_id(last, first, year, number)
#      student_id("Cruz", "Juan", 2026, 7) returns "26-CJ-0007"
#      That is: last 2 digits of the year, a dash, the first letter of the last name and of the
#      first name in capitals, a dash, and the number padded with zeros to 4 digits.


def letter_grade(avg):
    # TODO
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"
    


def average(scores, drop_lowest=False):
    # TODO
    if len(scores) == 0:
        return 0
    nscores  = scores.copy()
    if drop_lowest and len(nscores) > 1:
        nscores.remove(min(nscores))
    return round(sum(nscores)) / len(nscores)

def format_name(raw):
    # TODO
    last, first = raw.split(",")
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    
    return last + ", " + first



def student_id(last, first, year, number):
    # TODO
    return f"{str(year)[-2]}-{last[0].upper()}{first[0].upper()}"

if __name__ == "__main__":
    print(letter_grade(93))
    print(average([70, 80, 90]))
    print(format_name("  causing allan,  rheymart Corpuz "))
    print(student_id("Causing", "Lanz", 2026, 12))