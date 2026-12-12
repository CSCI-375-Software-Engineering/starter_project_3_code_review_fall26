# Starter Project 3: Code Review Summary Report

**Name:** Edward Kofi Sie  
**Course:** CSCI 375 - Software Engineering  
**Institution:** Howard University  
**Project:** Boggle Solver Code Review  

## 1. Project Overview

The purpose of this project was to review an existing
software implementation, provide constructive feedback
to a peer, incorporate feedback received, and improve
the overall quality of the source code.

My Boggle Solver uses depth-first search (DFS) and
backtracking to identify valid dictionary words on a
Boggle board. I implemented prefix pruning using a set
of dictionary prefixes to avoid exploring paths that
cannot produce valid words. The implementation also
handles input validation, case-insensitive word
matching, diagonal movement, and the prevention of
reusing the same tile within a search path.

## 2. Peer Review Feedback Received

The feedback received from Evan Smiley focused on
improving the readability, formatting, and documentation
of my implementation. Particular attention was given
to PEP 8 compliance, comment indentation, and the
documentation of the DFS algorithm.

Although my original implementation passed the
regression tests, the review helped identify areas
where the code could be made easier for another
developer to understand and maintain.

I preserved the original implementation in
boggle_solver.py.orig before making any changes.

## 3. Peer Review Feedback Provided

As part of the assignment, I reviewed Evan Smiley's
Boggle Solver implementation in pull request #21.

One of the concerns I identified was the use of eval().
This function can introduce security vulnerabilities
when it processes untrusted input because it can
execute arbitrary Python expressions.

I recommended using a safer approach to input parsing,
depending on the expected input format. This review
helped me understand that software quality goes beyond
whether a program produces the correct output. Security,
readability, and maintainability are equally important
considerations.

## 4. Static Analysis and Code Improvements

I used pycodestyle to evaluate the original source code
against PEP 8 formatting standards. The initial analysis
identified 18 violations across the implementation and
regression test files.

The identified issues included:

- Lines exceeding the recommended character limit.
- Incorrect comment formatting and indentation.
- Missing whitespace after commas.
- Excessive or insufficient blank lines.
- Inconsistent indentation in the test file.
- Module-level imports appearing after executable code.

I used autopep8 to address formatting issues and made
additional manual corrections where necessary.

I also added docstrings to the Boggle class,
getSolution() method, and DFS helper function to
explain their responsibilities more clearly.

The hardcoded Codio workspace path was removed from
the regression test file to improve portability.

I retained the original getSolution() method name
to maintain compatibility with the existing tests.
The underlying DFS algorithm and prefix pruning
approach were also preserved.

After completing the corrections, I ran pycodestyle
again and confirmed that no violations remained.

| File | Before Review | After Review |
| --- | ---: | ---: |
| boggle_solver.py | 11 | 0 |
| test_boggle_solver.py | 7 | 0 |
| Total | 18 | 0 |

## 5. Regression Testing

Regression testing was performed before and after
the code review improvements using pytest.

The test suite consisted of 24 test cases covering:

- Different board sizes.
- Horizontal, vertical, and diagonal word searches.
- Empty grids and dictionaries.
- Invalid input types and irregular grids.
- Case-insensitive word matching.
- Duplicate letters and tile reuse restrictions.
- Minimum word length requirements.
- Special letter combinations, including Qu.

Before making changes, all 24 tests passed.
After implementing the review feedback and formatting
corrections, all 24 tests passed again.

| Metric | Before Review | After Review |
| --- | ---: | ---: |
| Total tests | 24 | 24 |
| Passed | 24 | 24 |
| Failed | 0 | 0 |
| Pass rate | 100% | 100% |
| Execution time | 0.03s | 0.02s |

These results indicate that the improvements did not
introduce regressions detectable by the existing
test suite.

The execution times are individual test runs and
are not sufficient to establish a performance
improvement.

## 6. Lessons Learned and Reflection

One of the major lessons I learned from this project
is that having a working program does not necessarily
mean the program meets good software engineering
standards.

My original implementation passed all the regression
tests, but static analysis still identified several
areas that needed improvement. This showed me the
importance of combining functional testing with code
reviews and automated quality checks.

Reviewing another student's implementation also gave
me the opportunity to look at software from a
different perspective. It helped me pay more attention
to security, documentation, and decisions that could
affect the maintainability of a program.

Going forward, I intend to incorporate static analysis,
regression testing, and peer reviews earlier in my
software development process rather than waiting until
the implementation is complete.

## 7. Conclusion

The code review process improved the readability,
documentation, formatting, and portability of my
Boggle Solver implementation while preserving its
existing functionality.

All 18 identified PEP 8 violations were resolved,
and all 24 regression tests passed after the changes.

The original source code, revised implementation,
regression tests, and static analysis results are
included in the submission folder for comparison
and verification.

## References

- [My Pull Request #16](https://github.com/CSCI-375-Software-Engineering/starter_project_3_code_review_fall26/pull/16)
- [Peer Review - Pull Request #21](https://github.com/CSCI-375-Software-Engineering/starter_project_3_code_review_fall26/pull/21)
- [PEP 8 - Python Style Guide](https://peps.python.org/pep-0008/)
- [Pytest Documentation](https://docs.pytest.org/)
