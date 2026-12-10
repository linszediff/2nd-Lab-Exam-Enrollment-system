import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CALLER = r'''
import json, sys, importlib
sys.path.insert(0, sys.argv[1])
mod = importlib.import_module(sys.argv[2])
args, kwargs = json.loads(sys.argv[4])
result = getattr(mod, sys.argv[3])(*args, **kwargs)
print("@@" + json.dumps({"result": result, "args": args}))
'''


def run(script, *lines):
    """Run a student program, type the lines, return its non-empty output lines."""
    p = subprocess.run(
        [sys.executable, os.path.join(ROOT, script)],
        input="\n".join(str(x) for x in lines) + "\n",
        capture_output=True, text=True, timeout=5, cwd=ROOT,
    )
    return [line.strip() for line in p.stdout.splitlines() if line.strip()]


def call(script, func, *args, **kwargs):
    """Import a student file in a fresh process, call one function, return (result, args_after_call)."""
    module = script[:-3]
    p = subprocess.run(
        [sys.executable, "-c", CALLER, ROOT, module, func, json.dumps([list(args), kwargs])],
        input="", capture_output=True, text=True, timeout=5, cwd=ROOT,
    )
    lines = [l for l in p.stdout.splitlines() if l.startswith("@@")]
    if not lines:
        raise AssertionError(f"{script}: could not call {func}(): {(p.stderr or 'no output').strip()[-300:]}")
    data = json.loads(lines[-1][2:])
    return data["result"], data["args"]


def same(a, b):
    num = (int, float)
    if isinstance(b, num) and not isinstance(b, bool):
        return isinstance(a, num) and not isinstance(a, bool) and abs(a - b) < 1e-9
    if isinstance(b, dict):
        return isinstance(a, dict) and a.keys() == b.keys() and all(same(a[k], b[k]) for k in b)
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


class Base(unittest.TestCase):
    script = ""

    def chk(self, func, args, expected, **kwargs):
        got, after = call(self.script, func, *args, **kwargs)
        self.assertTrue(same(got, expected), f"{func}{tuple(args)} gave {got!r}, expected {expected!r}")
        self.assertEqual(after, list(args), f"{func}() changed the list or dict that was passed in")


S = [
    {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
    {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
    {"name": "Cara Diaz", "section": "9A", "scores": [70, 75, 80]},
    {"name": "Dan Reyes", "section": "9B", "scores": [95, 90, 100]},
    {"name": "Eli Tan", "section": "9A", "scores": [60, 55, 52]},
]
AFTER = [
    {"name": "Ana Lim", "section": "9A", "scores": [92, 95, 100]},
    {"name": "Ben Cruz", "section": "9B", "scores": [90, 95, 100]},
    {"name": "Cara Diaz", "section": "9A", "scores": [70, 75, 80]},
    {"name": "Dan Reyes", "section": "9B", "scores": [95, 90, 100]},
    {"name": "Eli Tan", "section": "9A", "scores": [70, 60, 59]},
]


class Task1BugHunt(Base):
    script = "task1_bughunt.py"

    def stats(self, scores, expected): self.chk("class_stats", [scores], expected)

    def test_simple(self): self.stats([70, 80, 90], [90, 70, 80])
    def test_single_score(self): self.stats([100], [100, 100, 100])
    def test_four_scores(self): self.stats([88, 72, 95, 60], [95, 60, 78.75])
    def test_first_is_lowest(self): self.stats([40, 90, 100], [100, 40, 76.67])
    def test_first_is_highest(self): self.stats([100, 50, 60], [100, 50, 70])
    def test_rounding(self): self.stats([85, 90, 91], [91, 85, 88.67])


class Task2Functions(Base):
    script = "task2_functions.py"

    def test_letter_grade(self):
        for avg, grade in [(95, "A"), (90, "A"), (89.99, "B"), (80, "B"), (79.5, "C"), (70, "C"),
                           (69.99, "D"), (60, "D"), (59.99, "F"), (0, "F")]:
            with self.subTest(avg=avg):
                self.chk("letter_grade", [avg], grade)

    def test_average(self):
        self.chk("average", [[80, 90, 100]], 90.0)
        self.chk("average", [[88, 91, 79, 95]], 88.25)
        self.chk("average", [[70, 85, 92]], 88.5, drop_lowest=True)
        self.chk("average", [[50]], 50.0, drop_lowest=True)
        self.chk("average", [[]], 0.0)

    def test_format_name(self):
        self.chk("format_name", ["  dela CRUZ,  juan  carlo "], "Dela Cruz, Juan Carlo")
        self.chk("format_name", ["SANTOS,ben"], "Santos, Ben")
        self.chk("format_name", [" lim , ANA "], "Lim, Ana")

    def test_student_id(self):
        self.chk("student_id", ["Cruz", "Juan", 2026, 7], "26-CJ-0007")
        self.chk("student_id", ["lim", "ana", 2025, 1234], "25-LA-1234")
        self.chk("student_id", ["  santos", "Ben", 2027, 45], "27-SB-0045")


class Task3Lists(Base):
    script = "task3_lists.py"

    def test_rank_students(self):
        self.chk("rank_students", [S], ["Ana Lim", "Dan Reyes", "Ben Cruz", "Cara Diaz", "Eli Tan"])
        self.chk("rank_students", [[S[3], S[0]]], ["Ana Lim", "Dan Reyes"])

    def test_honor_roll(self):
        self.chk("honor_roll", [S], ["Ana Lim", "Dan Reyes"])
        self.chk("honor_roll", [S], ["Ana Lim", "Ben Cruz", "Cara Diaz", "Dan Reyes"], minimum=75)
        self.chk("honor_roll", [S], [], minimum=100)

    def test_group_by_section(self):
        self.chk("group_by_section", [S], {"9A": ["Ana Lim", "Cara Diaz", "Eli Tan"], "9B": ["Ben Cruz", "Dan Reyes"]})

    def test_section_averages(self):
        self.chk("section_averages", [S], {"9A": 75.22, "9B": 90.0})

    def test_most_improved(self):
        self.chk("most_improved", [S, AFTER], ["Ben Cruz", 10.0])
        self.chk("most_improved", [S, S], ["Ana Lim", 0.0])


class Task4Loops(unittest.TestCase):
    def go(self, commands, expected):
        self.assertEqual(run("task4_loops.py", *commands), expected)

    def test_enroll(self):
        self.go(["ENROLL 9A ana lim", "ENROLL 9b Ben Cruz", "QUIT"],
                ["Enrolled: Ana Lim in 9A", "Enrolled: Ben Cruz in 9B", "Goodbye"])

    def test_duplicate_with_messy_text(self):
        self.go(["ENROLL 9A Ana Lim", "  enroll  9a   ANA   LIM ", "QUIT"],
                ["Enrolled: Ana Lim in 9A", "Already enrolled: Ana Lim", "Goodbye"])

    def test_section_full(self):
        self.go(["ENROLL 9A a one", "ENROLL 9A b two", "ENROLL 9A c three", "ENROLL 9A d four", "ENROLL 9B d four", "QUIT"],
                ["Enrolled: A One in 9A", "Enrolled: B Two in 9A", "Enrolled: C Three in 9A",
                 "Section 9A is full", "Enrolled: D Four in 9B", "Goodbye"])

    def test_drop_frees_a_seat(self):
        self.go(["ENROLL 9A a one", "ENROLL 9A b two", "ENROLL 9A c three", "DROP 9A b two", "DROP 9A b two",
                 "ENROLL 9A d four", "QUIT"],
                ["Enrolled: A One in 9A", "Enrolled: B Two in 9A", "Enrolled: C Three in 9A",
                 "Dropped: B Two from 9A", "Not found: B Two in 9A", "Enrolled: D Four in 9A", "Goodbye"])

    def test_list_sorted_and_empty(self):
        self.go(["ENROLL 9A cara diaz", "ENROLL 9A ana lim", "LIST 9A", "LIST 10b", "QUIT"],
                ["Enrolled: Cara Diaz in 9A", "Enrolled: Ana Lim in 9A", "9A (2/3): Ana Lim, Cara Diaz",
                 "10B (0/3): empty", "Goodbye"])

    def test_count(self):
        self.go(["COUNT", "ENROLL 9A ana lim", "ENROLL 9B ben cruz", "ENROLL 9B cara diaz", "COUNT", "QUIT"],
                ["Total enrolled: 0", "Enrolled: Ana Lim in 9A", "Enrolled: Ben Cruz in 9B",
                 "Enrolled: Cara Diaz in 9B", "Total enrolled: 3", "Goodbye"])

    def test_blank_unknown_and_missing(self):
        self.go(["", "hello", "ENROLL 9A", "drop", "LIST", "QUIT"],
                ["Unknown command: HELLO", "Missing details", "Missing details", "Missing details", "Goodbye"])

    def test_nothing_runs_after_quit(self):
        self.go(["COUNT", "QUIT", "COUNT", "ENROLL 9A ana lim"], ["Total enrolled: 0", "Goodbye"])


class Task5Program(unittest.TestCase):
    def go(self, lines, expected):
        self.assertEqual(run("task5_program.py", *lines), expected)

    def test_basic_report(self):
        self.go([4, "lim, ana;90,95,100", "cruz, ben;80,85,90", "diaz, cara;70,75,80", "reyes, dan;50,55,60"], [
            "1. Lim, Ana | 95.00 | A", "2. Cruz, Ben | 85.00 | B", "3. Diaz, Cara | 75.00 | C",
            "4. Reyes, Dan | 55.00 | F", "---", "Class average: 77.50", "Highest: Lim, Ana (95.00)",
            "Passed: 3 Failed: 1"])

    def test_tied_ranks(self):
        self.go([4, "reyes, dan;95,90,100", "tan, eli;60,55,50", "lim, ana;90,95,100", "cruz, ben;80,85,90"], [
            "1. Lim, Ana | 95.00 | A", "1. Reyes, Dan | 95.00 | A", "3. Cruz, Ben | 85.00 | B",
            "4. Tan, Eli | 55.00 | F", "---", "Class average: 82.50", "Highest: Lim, Ana (95.00)",
            "Passed: 3 Failed: 1"])

    def test_messy_single_student(self):
        self.go([1, "  dela CRUZ,  juan  carlo ;88,91,79"], [
            "1. Dela Cruz, Juan Carlo | 86.00 | B", "---", "Class average: 86.00",
            "Highest: Dela Cruz, Juan Carlo (86.00)", "Passed: 1 Failed: 0"])

    def test_rounding_and_pass_mark(self):
        self.go([3, "cruz, mo;60,60,59", "abad, kim;90,90,89", "bato, lia;60,60,60"], [
            "1. Abad, Kim | 89.67 | B", "2. Bato, Lia | 60.00 | D", "3. Cruz, Mo | 59.67 | F", "---",
            "Class average: 69.78", "Highest: Abad, Kim (89.67)", "Passed: 2 Failed: 1"])


if __name__ == "__main__":
    unittest.main()
