# Lab Exam 2, Set A: Enrollment and Grading System (Python + Git)

This is your second individual lab exam. You will build parts of a school enrollment and grading system. It covers Git, **loops, lists, dictionaries and functions**. You may use your notes and the Python slides. No chat apps, no AI tools, no copying from classmates.

Time: 2 hours 30 minutes. Your commit times are part of the grade.

## Part A: Get set up (10 minutes)

1. Click **Fork** (top right of this page) to copy this repo to your own GitHub account.
2. Clone YOUR fork. Replace `<your-username>` with your GitHub username:

   ```
   git clone https://github.com/<your-username>/enrollment-grading-lab.git
   cd enrollment-grading-lab
   ```
3. Tell Git who you are. Use your REAL full name, because your grade depends on it:

   ```
   git config user.name "Juan Dela Cruz"
   git config user.email "your-github-email@example.com"
   ```
4. Run `git status` and `git log --oneline` to see where you are.

## Part B: The five tasks (2 hours)

Open each file, read the notes at the top, write your code, and test with:

```
python -m unittest -v
```

Many tests will fail at the start. That is normal. Your job is to turn them green.

| File | What you do | Points |
|---|---|---|
| `task1_bughunt.py` | Find and fix three or more bugs in a function with a loop | 10 |
| `task2_functions.py` | Write four functions (return values, default parameters) | 15 |
| `task3_lists.py` | Write five functions that work on lists and dictionaries | 15 |
| `task4_loops.py` | An enrollment desk: a command loop (ENROLL, DROP, LIST, COUNT, QUIT) with a dictionary of lists | 25 |
| `task5_program.py` | A class report: read students, rank them (with ties), grade them and print a summary | 15 |

**How the tests work**
- Tasks 1 to 3 are **functions**. The tests import your file and call your functions, so keep the function names and parameters exactly as written. Your functions must **return** their answer (not print it), and must not call `input()` at the top of the file. Put any practice code under `if __name__ == "__main__":`.
- Your functions must not change the lists or dictionaries they receive.
- Tasks 4 and 5 are **programs**. The tests run your file, type the input for you, and compare your printed lines exactly. Never put text inside `input()`. Write `input()`, not `input("Command: ")`.

**One commit per task.** When a task is done, commit ONLY that file before you start the next one:

```
git add task1_bughunt.py
git commit -m "Fix class_stats bugs: loop skipped the first score, wrong start values, and // instead of /"
```

Do the same for each file, with a clear message that says what you did. For Task 1 your message must say what the bugs were.

Rules:
- Do NOT edit anything in the `tests` folder.
- Do not squash, rewrite or delete your commits.
- Task 5 reuses your own code from earlier tasks, so finish those first and copy what you need.
- Do not stop at the first green test. The tests check edge cases: empty lists, ties, exact boundaries and messy input.

## Part C: Hand in (20 minutes)

1. `git log --oneline` should show at least 5 commits of your own.
2. `git push origin main`
3. On GitHub, open your fork and click **Contribute > Open pull request**.
4. Title the pull request exactly: `Section - Surname, Firstname` (example: `9A - Dela Cruz, Juan`).
5. Show your instructor the pull request page before you leave.

No pull request means no grade, because the pull request is how your work reaches your instructor.

## Grading (100 points)

| What | Points |
|---|---|
| Task 1 tests pass | 10 |
| Task 2 tests pass | 15 |
| Task 3 tests pass | 15 |
| Task 4 tests pass | 25 |
| Task 5 tests pass | 15 |
| One separate commit for each task file | 10 |
| Clear commit messages (not empty, not "asdf") | 4 |
| All commits made during the exam time | 3 |
| Pull request title in the right format | 3 |
