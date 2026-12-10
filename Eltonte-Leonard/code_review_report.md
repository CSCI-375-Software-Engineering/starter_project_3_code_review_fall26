# Code Review Summary Report: Boggle Solver

Eltonte Leonard · CSCI 375 Software Engineering · Starter Project #3
Code review partner: Dean Kuiate

## 1. Overview

I put my Boggle solver from Assignment #2 on its own branch (eltonte-leonard-review) and opened a pull request (PR #26). Dean Kuiate reviewed my code and I reviewed his (PR #11). I then updated my solver based on his feedback, keeping the old version as boggle_solver.py.orig, and used pycodestyle in Codio to fix all style problems. Dean was not in the class GitHub organization, so he could not be assigned as a formal reviewer. Because the repository is public, he left his review as comments on my PR instead.

My solver uses depth-first search from every tile, moving to neighboring tiles (including diagonals) and using each tile once per word. It handles "Qu" and "St" tiles, ignores case, and only counts words of 3 or more letters.

## 2. Feedback I Received

- Speed: my code looped over the whole dictionary and uppercased every word at each step of the search. Dean suggested uppercasing once and using a set for prefix checks.
- Duplicates: checking whether a word was already in the solution list is a linear search. He suggested a set.
- Documentation: he asked for docstrings, especially explaining the grid format.
- Test words: he asked for a comment on which words in main() can't be found on purpose. He named "stqura", but that word can be spelled on the grid. The words actually left out on purpose are "arty", "egg" and "not", so my comment names those.

## 3. Feedback I Gave

- Input checking: Dean's dictionary check didn't make sure each entry was a string, so an entry like None would crash. I asked if we could check each entry the way his grid check does.
- Magic number: I suggested a named constant like MIN_WORD_LENGTH instead of a bare 3.
- Output: his solver returned lowercased words from a set. I asked whether this would fail tests expecting the original spelling, and whether sorting the result would make the order predictable.

I also praised his prefix set, which keeps the search fast.

## 4. Improvements I Implemented

- The dictionary is now uppercased once. The solver builds a set of every prefix and a lookup from each uppercase word to its original spelling, so each search step is a single set lookup instead of a loop over the dictionary.
- Found words are tracked in a set, so the duplicate check is fast.
- The minimum word length is now the constant MIN_WORD_LENGTH.
- I added docstrings and the comment in main() about the words left out on purpose.

With a 20,000-word dictionary, solving one grid went from about 1.54 seconds to about 0.02 seconds.

## 5. Static Analysis Results

pycodestyle found 51 problems in my original solver, mostly from using 2-space indents. The rest were missing spaces after commas, lines over 79 characters, wrong blank-line spacing and a missing final newline. My test file had 43 problems of the same kinds. I used autopep8 for most fixes and fixed long lines by hand.

One automatic fix caused a problem. autopep8 moved the import of Boggle above the line that adds the Codio workspace to the path, which could break the tests. I moved it back and marked it as intentional. Both files now have 0 problems.

## 6. Regression Testing

- I ran the old and new solvers on 1,000 random grids and dictionaries. They returned the same words in the same order every time.
- All 26 of my unit tests pass.
- I reran the Codio autograder checks after the final fixes.

Rerunning pycodestyle after every change also caught one comment that a later edit had pushed to 80 characters.

## 7. Reflection

Code review caught a problem my tests didn't. My solver passed all my tests, but Dean noticed it would be slow on a real dictionary, because my test dictionaries were small. Fixing it made the solver about 75 times faster without changing its results. Reviewing Dean's code taught me to phrase suggestions as questions and to double-check them before posting. I also learned to check a reviewer's comments, since one of Dean's examples turned out to be wrong. The linter made style easy to fix, but I learned that automatic fixes still need testing afterward.
