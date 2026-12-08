###### STRINGS

String is a data type used to represent textual information
JS allows three ways to write strings;
"luna"
'luna'
`luna`

## STRING LENGTH

It tells you the number of characters in a string.
The property used is .length
Spaces also count.

## ACCESSING INDIVIDUAL CHARACTERS

JS allows you to access characters using their index.
An index is the position of a character in a string.
Js indexng starts from zero.
Negative indexing counts from the end. with the use of .at

## CHANGING LETTER CASES

There are two very useful string methods:

- toUpperCase():
  Converts all letters to uppercase. e.g;
  console.log(name.toUpperCase());
- toLowerCase():
  Converts all letters to lowercase. e.g;
  console.log(name.toLowerCase());

## REMOVING EXTRA SPACES

Sometimes users accidently enter spaces before or after their text.
JS provides .trim().
e.g; let username = " luna ";
console.log(username.trim());
trimStart() or trimEnd(), could be used too
