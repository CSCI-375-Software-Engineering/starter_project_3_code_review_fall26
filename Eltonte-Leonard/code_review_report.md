# Code Review Summary Report: Boggle Solver

**Eltonte Leonard** · CSCI 375 Software Engineering · Starter Project #3
Code review partner: Dean Kuiate

## 1. Overview

This assignment followed a team-style workflow for my Boggle solver from Assignment #2. I put the solver in my own subfolder on a branch (`eltonte-leonard-review`) and opened a pull request (PR #26) into `main`. My partner, Dean Kuiate, reviewed my code, and I reviewed his (PR #11). Next I updated my solver based on his feedback, keeping the earlier version as `boggle_solver.py.orig`. Last, I ran the pycodestyle linter on my solver and my unit tests in Codio and fixed every style problem it found.

Dean had not been added to the CSCI-375 GitHub organization, so GitHub would not let me assign him as a formal reviewer. Because the repository is public, he could still leave inline review comments. I added a comment to my PR saying he was my assigned reviewer.

My solver uses depth-first search (DFS). It starts at every tile and follows neighboring tiles, including diagonals, using each tile at most once per word. It handles two-letter tiles like "Qu" and "St", ignores case, counts only words of 3 or more letters, and returns each word the way it was written in the dictionary.

## 2. Feedback I Received

Dean said the solution was solid and that efficiency on larger dictionaries was the main thing holding it back. His inline comments were:

- **Speed.** At every step of the search, my code looped over the whole dictionary and called `.upper()` on every word. He suggested uppercasing the words once in `setDictionary` and using a set (or a trie) for prefix checks.
- **Duplicate check.** `matched_word not in self.solution` searches the whole list every time. He suggested keeping found words in a set.
- **Documentation.** He asked for docstrings, especially to explain the format of the grid.
- **Test words in `main()`.** He suggested a comment explaining which dictionary words are left out on purpose. He named "egg" and "stqura". When I checked, "stqura" can be spelled on the grid. The words that are actually missing on purpose are "arty", "egg" and "not", so my comment names those.

## 3. Feedback I Gave

I reviewed Dean's solver, using "we" and asking questions instead of giving orders. My inline comments were:

- **Edge case in input checking.** The dictionary check only made sure the dictionary was a non-empty list. An entry like `None` would crash when `.lower()` was called on it. I asked whether we could also check that every entry is a string, like his grid check does for tiles.
- **Magic number.** The minimum word length `3` appeared directly in the code. I suggested a named constant like `MIN_WORD_LENGTH` to make the rule clearer and easier to change.
- **Output spelling and order.** His solver lowercased words and collected them in a set. I asked whether a word like "ABEF" would come back as "abef" and fail tests that expect the original spelling. I also asked whether `sorted(found)` would make the output order predictable.

In my summary, I praised his prefix set, which keeps the search fast by stopping paths that can't lead to any word.

## 4. Improvements I Implemented

- **Precomputed lookups.** `setDictionary` now uppercases each word once. It builds a dictionary from each uppercase word to the word as written, plus a set of every prefix of every word. The search does one set lookup per step instead of looping over the dictionary, and stops right away when no word starts with the current path.
- **Set for found words.** Words already found are kept in a set, so the duplicate check is fast. The solution list still keeps the order in which words were found.
- **Named constant.** The minimum word length is now `MIN_WORD_LENGTH = 3`, the same fix I suggested to Dean.
- **Docstrings and comments.** I added a class docstring explaining the grid format, the "Qu"/"St" tiles and the matching rules, and docstrings on every public method. I also added the comment in `main()` about the words left out on purpose.
- **Fewer helper methods.** I removed the two helpers that looped over the dictionary, because the precomputed lookups replace them.

With a 20,000-word dictionary, solving one 4x4 grid dropped from about 1.54 seconds to about 0.02 seconds.

## 5. Static Analysis Results

pycodestyle found **51 problems** in my original solver. Most were E111 (indents that are not a multiple of four), because I had used 2-space indents. The others were:

- missing spaces after commas
- lines over 79 characters
- the wrong number of blank lines around functions and methods
- a missing newline at the end of the file

I used autopep8 for the indentation and spacing, then wrapped the long lines by hand.

My test file `tests.py` had **43 problems**: 2-space indents, blank lines containing spaces, a space before a parenthesis, comments without a space after `#`, and missing blank lines between classes. One problem needed care. pycodestyle reports E402 when an import is not at the top of the file. My tests must add the Codio workspace to `sys.path` before importing `Boggle`. autopep8 moved the import above that line, which could break the import when tests run from another folder. I moved it back and marked it `# noqa: E402` to show the order is on purpose. Both files now report **0 problems**.

## 6. Regression Testing

After each round of changes, I checked that nothing broke:

- I ran the old and new solvers side by side on **1,000 random grids and dictionaries**, including "Qu"/"St" tiles, non-square grids and mixed-case words. They returned the same words in the same order every time.
- The output of `main()` is identical before and after.
- All **26 of my unit tests** pass. They cover grids from 1x1 to 15x15, empty grids, words shorter than 3 letters, diagonal paths, tiles that can't be reused, duplicate paths and "Qu"/"St" words.
- I reran the Codio autograder checks for the solver, the unit tests and the instructor's tests after the final fixes.

Running the tests after the formatting changes paid off. A small edit while fixing style pushed one comment to 80 characters, and running pycodestyle again caught it.

## 7. Reflection

This project showed me that code review catches problems that tests don't. My solver passed all my tests, but Dean pointed out that it would slow down badly on a real dictionary. I hadn't thought about that, because my test dictionaries were small. Fixing it made the solver about 75 times faster without changing what it returns.

Reviewing Dean's code was useful too. Explaining my suggestions as questions made me double-check that each one was right before I posted it. I also learned that a reviewer can be wrong: one of the words in his comment can actually be spelled on the board, so I checked before changing my code.

The linter made style a checklist instead of a matter of opinion, and autopep8 fixed most of it quickly. It also showed me that automatic fixes still need checking: one "fix" moved an import in a way that could break the tests. In general, I learned to save the original, change one thing at a time, and rerun the tests after every change.
