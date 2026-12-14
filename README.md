# Week 3 Assignment on Conditions and Loops

- `grade_reporter.py`: Loops through student scores, assigns letter grades with `if / elif / else`, tracks pass and fail counts, and prints the average rounded to one decimal place.
- `bug_hunt.py`: Fixes syntax, logic, and type errors in a `while` loop so it sums the numbers from 1 to 5.

The hardest bug in Part B was using `count < 5` instead of `count <= 5` because Python did not raise an error and still printed a valid-looking output. Even after fixing the syntax and type errors, the program printed `10` instead of `15` (`1 + 2 + 3 + 4 + 5`), which showed the loop stopped before adding `5`.
