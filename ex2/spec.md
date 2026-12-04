# EXERCISE 2 — Spec-First Feature

Don't type the code. Type the SPEC. Paste this whole block into
Copilot Chat (select the Python file `grade_calculator.py` — create
an empty file first, so Copilot knows where the code goes).

--------------------------------------------------------------------
Write a Python function `class_average(filename)` that:

ROLE:     a small utility for a teacher's gradebook
INPUT:    a CSV file with header `name,score` — scores are integers
          out of 100, but SOME scores may be missing (empty cell)
OUTPUT:   the class average as a float, rounded to 1 decimal place
BEHAVIOR: - missing scores are EXCLUDED from the average
          (a student with no score does not count as a 0)
          - a completely empty file (header only) returns 0.0
          - the file may have extra spaces around names: strip them
STYLE:    plain Python + csv module only, no pandas.
          Include 3 doctest-style examples in the docstring.

Then complete the file by calling it with the grades.csv file as an input
--------------------------------------------------------------------

YOUR JOB AFTER CHAT ANSWERS (the VERIFY step — this is the exercise):
  1. READ every line before running anything.
  2. Mark any line you cannot explain in plain English.
  3. Predict: which of the behaviors above will the code get WRONG?
  4. Run it with the test CSV and check against your prediction.
  5. If anything failed → refine: go back to chat, name the exact
     failure, ask for the fix.