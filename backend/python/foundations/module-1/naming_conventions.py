# Naming conventions are standard practices developers follow when naming variables, functions, classes and other elements in their code.
# Good naming makes code readable, understandable and maintainable
# FOUR MAJOR NAMING STYLES
# Snake case: words are separated using underscore. e.g: kim_taehyung. It is used for variables and functions
# Pascal case: every word begins with a capital letter. e.g: KimTaehyung. It is used for classes
# Upper case: all letters are in uppercase, with underscores separating words. e.g: KIM_TAEHYUNG. It is used for constants
# Camel case: the first word starts in lowercase; subsequent words starts in uppercase. e.g: kimTaehyng. It is more common in JavaScript.

# PYTHON KEYWORDS
# Keywords are reserved words in python that have special meanings and purposes.
# It can't be used as ordinary variable or function names.
# e.g: if. This produces a syntax error becoz if is reserved for python keyword.
# Other examples include
# if - conditional statement
# else - alternative condition
# elif - additional condition
# for - looping
# while - repeated execution
# def - defining functions
# return - returns a value
# class - creatingg classes
# import - importing modules
# True  - boolean true
# Fasle  - boolean false
# None - represents absence of value
# and - logical AND
# or - logical OR
# not - logical NOT
# break - stops a loop
# continue - skips to the next loop iteration
# pass - placeholder statement

# HOW TO CHECK FOR KEYWORDS
# Python has a built-in module called keyword
import keyword

print(keyword.kwlist)

# output
[
    "False",
    "None",
    "True",
    "and",
    "as",
    "assert",
    "async",
    "await",
    "break",
    "class",
    "continue",
    "def",
    "del",
    "elif",
    "else",
    "except",
    "finally",
    "for",
    "from",
    "global",
    "if",
    "import",
    "in",
    "is",
    "lambda",
    "nonlocal",
    "not",
    "or",
    "pass",
    "raise",
    "return",
    "try",
    "while",
    "with",
    "yield",
]
# You can also ceck whether a particular word is a keyword:
print(keyword.iskeyword("lambda"))
print(keyword.iskeyword("sorry"))
