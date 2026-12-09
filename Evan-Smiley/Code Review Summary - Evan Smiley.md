{\rtf1\ansi\ansicpg1252\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;\red248\green249\blue250;}
{\*\expandedcolortbl;;\cssrgb\c97868\c98261\c98409;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs22 \cf0 Code Review Summary - Evan Smiley\
\
\pard\pardeftab720\sa320\partightenfactor0
\cf0 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 Overview\
For this assignment, I built a Boggle solver Python program. My approach focused on a well-structured implementation using input parsing and DFS logic, with prefix pruning to improve search efficiency. Once the solver was working, I did a peer code review of a partner's work and incorporated the feedback I received on my own code.\
Feedback You Received\
My partner noted that the solver was well-structured, specifically praising the organization of the input parsing and DFS logic, and the use of prefix pruning as a good way to improve search efficiency. They suggested three key improvements: replacing eval() with a safer alternative, reducing unnecessary copies of the visited set during DFS, and improving input validation for edge cases. They felt these changes would make the solver safer, more efficient, and easier to maintain.\
Feedback You Gave\
I reviewed my partner's code and focused on PEP 8 consistency, particularly regarding comment indentations. I noted that the code was great overall and that the comments were minimal, but suggested adding a comment above dfs() to specify why it is needed. I also recommended adding details in the comments about the two-character tiles (e.g., "Qu", "IE") so it's clear how those are handled.\
Improvements You Implemented\
I implemented changes to make my code fit PEP 8 standards, mainly formatting and consistency updates. I also took the other suggestions from my partner into consideration during the revision process. Everything worked correctly after the changes.\
Static Analysis Results\
I addressed style and consistency issues, primarily focusing on PEP 8 formatting and comment indentations.\
Regression Testing\
After making these changes, I verified that everything worked correctly by re-running to make sure I didn\'92t create any accidental syntax errors.\
Reflection\
This process showed me the value of peer review in catching edge cases like eval() safety and input validation, while also highlighting how small formatting and documentation tweaks can make code easier to read and maintain for others.\
}