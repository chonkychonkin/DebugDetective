# Common Java and JavaScript Errors

## Java: NullPointerException
Meaning: you used an object reference that points to nothing (null).
Common causes: a variable declared but never created with new; a method that returned null; an array of objects whose elements were never filled.
Guiding questions: Which reference on the failing line could be null? Where was it assigned?

## Java: ArrayIndexOutOfBoundsException
Meaning: array index outside 0 to length-1.
Common causes: loop condition i <= arr.length; wrong index math.
Guiding questions: What is arr.length? What is the largest index the loop uses?

## Java: cannot find symbol
Meaning: the compiler cannot find a variable, method or class with that name.
Common causes: typo; missing import; variable declared in a different scope; wrong capitalization (Java is case-sensitive).
Guiding questions: Is the name declared before use and in scope? Does the spelling match exactly?

## Java: incompatible types
Meaning: a value of one type was assigned where another type is required.
Common causes: assigning double to int without a cast; String to int; missing return type match.
Guiding questions: What is the declared type on the left? What type does the right side produce?

## Java: missing return statement
Meaning: a method with a return type has a path that returns nothing.
Common causes: return only inside an if, with no else or final return.
Guiding questions: What should the method return if the condition is false?

## JavaScript: TypeError: undefined is not a function or cannot read properties of undefined
Meaning: you accessed a property or called a function on a value that is undefined or null.
Common causes: wrong property name; data not loaded yet (async); array index beyond the end; forgetting return in a function.
Guiding questions: Which value on that line is undefined? Use console.log to inspect it. Has the data arrived by then?

## JavaScript: ReferenceError: x is not defined
Meaning: a variable was used without being declared in scope.
Common causes: typo; let or const declared inside a block and used outside; missing import.
Guiding questions: Where is it declared, and is that scope visible here?

## JavaScript: == versus ===
Meaning: == converts types before comparing, === does not.
Common causes: comparing "5" and 5 and getting surprising results.
Guiding questions: What are the types of both sides? Which comparison do you intend?

## JavaScript: async code runs out of order
Meaning: code after a fetch or setTimeout runs before the result is ready.
Common causes: missing await; using a promise value directly; callbacks that run later.
Guiding questions: In what order do the console.log lines appear? Which line is waiting for a result?
