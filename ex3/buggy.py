"""
EXERCISE 3 — Break the Trust

This script RUNS. It PRINTS numbers. Nothing crashes.
It is wrong in THREE places, and your capstone judges would
notice every one of them.

STEP 1: Run it.  (python buggy.py)  Looks fine, right?
STEP 2: Ask Copilot Chat: "Find the bugs in this file."
        Note carefully what it finds — and what it MISSES.
STEP 3: Find the bugs yourself. You have the file `grades.csv`
        RIGHT THERE — the ground truth. Check every printed
        number against it by hand.
STEP 4: Count the students in the CSV. Count the students in
        the report. Explain the difference.
"""

import csv


FILE = "grades.csv"


def load_rows():
    """Load data rows, skipping the header."""
    with open(FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    return rows[1:]


def report():
    rows = load_rows()

    # ---- class average ----
    total = 0
    count = 0
    for r in rows:
        try:
            total += int(r["score"])
            count += 1
        except ValueError:
            pass

    avg = total / count
    print(f"Class average: {avg:.1f}")

    top_student = rows[0] 
    for r in rows:
        if int(r["score"]) > int(top_student["score"]):
            top_student = r
            
    print(f"Top student:  {top_student['name']} ({top_student['score']})")

report()