# Data types tells python what kind of value a variable holds.
# BUILT IN DATA TYPES
# NUMERIC TYPES:
# int - integers
# float - decimal values
# complex - complex numbers (2 + 3j)
# TEXT TYPE
# string (str)
# BOOLEAN TYPE (bool): it represents logical values
# True
# False
# SEQUENCE TYPES
# List (list): an ordered, mutable collection. Meaning you can change its contents
courses = ["Physiology", "Pharmacology", "Endocrinology"]
# Tuple (tuple): An ordered, immutable collection. Meaning its contents can't be changed after creation
cordinates = (20, 15)
# Range (range): represents a sequence of numbers
numbers = range(2, 5)
# MAPPING TYPE
# Dictionary (dict): stores information in key-value pairs
student = {"name": "Cynthia", "age": 19, "course": "Physiology"}
# You can retrieve information using its key:
print(student["name"])
# SET TYPES
# Sets store unique value
# Set (set): mutable collection of unique elements
values = {1, 2, 3, 4, 5}
# python removes duplicate values
# Frozen set (frozenset): an immutable set
value = frozenset({2, 5, 0, 1})
# BINARY TYPES
# Used for binary data
# bytes
# bytearray
# memoryview
# NONE TYPE
# It represents the absence of a value
