# A varibale is a container that stores data values in a program.
# RULE FOR NAMING VARIABLES
# Can contain letters (a-z, A-Z), digits (0-9) and underscore (_)
# Must start with a letter or underscore
# Cannot start with a digit
# Case-sensitive (name, Name and NAME are different)
# Cannot use python keywords (like, if, else, for, class, etc.)
# NAMING CONVENTIONS
# Python devs commonly use snake_case for variables.
# Print is used to display information
# CASTING
# If you want to specify the data type of a variable, this can be done with casting.
# Example
x = str(3)  # x will be '3'
y = int(3)  # y will be 3
z = float(3)  # z will be 3.0
# CHECKING VARIABLES WITH type()
# Python has a built-in function called type(). It tells us the data type of a value.
name = "Cynthia"
age = 19
level = 300

print(type(name))
print(type(age))
print(type(level))
# MANY VALUES TO MULTIPLE VARIABLES
# Python allows you to assign values to multiple variables in one line:

# Example
a, b, c = "Orange", "Banana", "Cherrb"
print(a)
print(b)
print(c)
# One Value to Multiple Variables
# And you can assign the same value to multiple variables in one line:

# Example
d = e = f = "Orange"
print(d)
print(e)
print(f)
# Unpack a Collection
# If you have a collection of values in a list, tuple etc. Python allows you to extract the values into variables. This is called unpacking.

# Example
# Unpack a list:

fruits = ["apple", "banana", "cherry"]
g, h, i = fruits
print(g)
print(h)
print(i)
# Global Variables
# Variables that are created outside of a function (as in all of the examples in the previous pages) are known as global variables.

# Global variables can be used by everyone, both inside of functions and outside.

# Example
# Create a variable outside of a function, and use it inside the function

x = "awesome"


def myfunc():
    print("Python is " + x)


myfunc()
# If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function.
# The global variable with the same name will remain as it was, global and with the original value.

# Example
# Create a variable inside a function, with the same name as the global variable

x = "awesome"


def myfunc():
    x = "fantastic"
    print("Python is " + x)


myfunc()

print("Python is " + x)

# The global Keyword
# Normally, when you create a variable inside a function, that variable is local, and can only be used inside that function.

# To create a global variable inside a function, you can use the global keyword.

# Example
# If you use the global keyword, the variable belongs to the global scope:


def myfunc():
    global x
    x = "fantastic"


myfunc()

print("Python is " + x)
# Also, use the global keyword if you want to change a global variable inside a function.

# Example
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:

x = "awesome"


def myfunc():
    global x
    x = "fantastic"


myfunc()

print("Python is " + x)
