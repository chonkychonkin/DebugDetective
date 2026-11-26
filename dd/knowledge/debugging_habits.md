# Debugging Habits and Techniques

## Read the stack trace from the bottom
The last line names the error type and message; the lines above show the path of calls. Find the last line that is in your own file, because that is where to start looking.
Guiding questions: What does the final line say in your own words? Which line of your file does the trace point to?

## Print debugging
Add print statements to show variable values and which branch ran. Print the value and its type before the failing line.
Guiding questions: What value did you expect at this point, and what does the print show?

## Rubber-duck debugging
Explain your code line by line out loud to an object or a friend. Gaps in your explanation often reveal the bug.
Guiding questions: Can you explain what this line does without looking at the next one?

## Reproduce and shrink the bug
Find the smallest input that still fails. Remove code until only the failing part remains.
Guiding questions: What is the shortest input that triggers the bug? Does it still fail if you delete this section?

## Change one thing at a time
Make a single change, then test again. Several changes at once hide which one mattered.
Guiding questions: What single change would test your current theory?

## Trace by hand with a table
Write each variable as a column and each loop pass as a row, then compare with what the program prints.
Guiding questions: At which row does the table first disagree with the output?

## Use a debugger and breakpoints
Pause the program at a line, step forward one line at a time, and watch variables change.
Guiding questions: Where would you place the first breakpoint, and which variables will you watch?

## Check your assumptions
Most bugs hide in something you assumed was true: a variable's type, a list's length, an input's format.
Guiding questions: Which assumption on this line have you not verified yet?

## Take a break and ask for help well
When stuck for a long time, rest, then write down what you expected, what happened and what you tried. A good question often solves the bug, and the same notes help an instructor help you.
Guiding questions: Can you write the expected versus actual result in two sentences?
