# Common Python Errors

## NameError: name 'x' is not defined
Meaning: Python met a name it has never seen in the current scope.
Common causes: typo in a variable or function name; using a variable before assigning it; defining it inside another function or an if-branch that did not run; forgetting to import a module.
Guiding questions: Where is this name first assigned? Is that line reached before the failing line? Does the spelling and capitalization match exactly?

## TypeError: unsupported operand or wrong argument
Meaning: an operation was applied to a value of the wrong type, such as adding a string and an int, or calling a function with the wrong number of arguments.
Common causes: input() returns a string, so math on it fails; concatenating str and int; forgetting self in a method; calling something that is not a function.
Guiding questions: What is the type of each value on that line? (print(type(x)) helps.) What type did you expect?

## IndexError: list index out of range
Meaning: you asked for a position that does not exist in the list or string.
Common causes: off-by-one in a loop (range(len(a)+1)); indexing an empty list; using the length as an index instead of length minus one.
Guiding questions: How many items does the list hold at that moment? What is the first and last valid index? What is the loop variable on the failing pass?

## KeyError
Meaning: a dictionary key you looked up does not exist.
Common causes: typo or different capitalization in the key; the key was never inserted; data from a file has extra spaces.
Guiding questions: What keys does the dictionary actually have? (print(d.keys())) Could dict.get() or an "in" check help?

## IndentationError and unexpected indent
Meaning: Python uses indentation to mark blocks, and the spacing is inconsistent.
Common causes: mixing tabs and spaces; a block body that is not indented; extra indent after pasting code.
Guiding questions: Which lines belong inside the block? Does your editor show tabs and spaces differently?

## SyntaxError: invalid syntax
Meaning: Python could not parse the code; the real mistake is often on or just before the reported line.
Common causes: missing colon after if, for, while, def; unclosed bracket or quote; using = instead of == in a condition; misspelled keyword.
Guiding questions: Does every if, for, while and def line end with a colon? Are all brackets and quotes closed on the previous line?

## AttributeError: object has no attribute
Meaning: you used a method or property that the object does not have.
Common causes: wrong type (a list where you expected a string); typo in the method name; a function returned None because it forgot to return a value; calling a string method on a number.
Guiding questions: What is the object's type? Did the previous function actually return something? (A common culprit: list.sort() returns None.)

## ValueError
Meaning: the type is right but the value is not acceptable, such as int("abc").
Common causes: converting user input that is not a number; unpacking the wrong number of values.
Guiding questions: What exact value reached this line? How could you check it before converting?

## Infinite loop in while
Meaning: the loop condition never becomes false, so the loop never ends and the program hangs or runs forever.
Common causes: the loop variable is never updated inside the loop; the update moves in the wrong direction; the condition compares the wrong variable.
Guiding questions: Which variable does the condition depend on? Where does it change in the loop body? Does it move toward making the condition false?

## Off-by-one error
Meaning: a loop or index runs one time too many or too few.
Common causes: range(n) ends at n-1; mixing < and <=; counting from 1 when indexes start at 0.
Guiding questions: Trace the first and last pass by hand. What values does the loop variable take?

## Mutable default argument
Meaning: a function remembers data between calls because the default value (like a list) is created once.
Common causes: def add(item, items=[]).
Guiding questions: What happens to the list after calling the function twice? When is the default value created?

## ZeroDivisionError
Meaning: a division or modulo by zero happened.
Common causes: dividing by a count that can be empty; a variable that was never updated from 0.
Guiding questions: Can the denominator ever be zero? What should the program do in that case?

## RecursionError: maximum recursion depth exceeded
Meaning: a function keeps calling itself without reaching a base case.
Common causes: missing or unreachable base case; the argument does not move toward the base case.
Guiding questions: What is the base case? Does each call get closer to it?
