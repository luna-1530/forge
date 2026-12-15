### _OPERATORS_

## WHAT ARE OPERATORS

Operators are symbols or keywords that tell JS to perform specific operations on values or variables.

## TYPES OF OPERATORS

1. Arithmetic Operators
2. Assignment Operators
3. Comparison Operators
4. Logical Operators
5. Conditional Operators

# ARITHMETIC OPERATORS

These operators perform mathematical calculations.
**Operator** **Name** **Example**

    +                                        Addition                                         10 + 5
    -                                        Subtraction                                      10 - 5
    *                                        Multiplication                                   10 * 5
    /                                        Division                                         10 / 5
    %                                        Modulus                                          10 % 3
    **                                       Exponetiation                                    2 ** 3
    ++                                       Increment                                        let x = 5; x ++ ; let z = x;
    --                                       Decrement                                        let x = 5; x -- ; let z = x;

####modulus returns the remainder after division

A typical arithmetic operation operates on two numbers. it could be actual numbers or variables, or expressions.

## OPERATOR PRECEDENCE

Operator precedence describes the order in which operations are performed in an arithmetic expression.

# ASSIGNMENT OPERATORS

Assignment operators assign values to variables or update their existing values.

|Operator| |Example| |Equivalent to|
= x = 5 x = 5
+= x += 5 x = x + 5
-= x -= 5 x = x - 5
_= x _= 5 x = x \* 5
/= x /= 5 x = x / 5
%= x %= 5 x = x % 5

**Logical Assignment Operators**
Operator Example Result
&&= x = true; x &&= 10 x = 10 ##Assigns y to x only if x is truthy
||= x = false; x ||= 10 x = 10 ##Assigns y to x only if x is falsy
??= x = null; x ??= 10 x = 10 ##Assigns y to x only if x is null or undefined

## The Spread (...) Operator: Those three dots ... are called the Spread Operator in JavaScript. 👩🏽‍💻

Think of them as an instruction that says:

"Take everything inside this array and spread it out individually."

# The ... operator splits iterables into individual elements.

Comparison Operators
Comparison operators are used to compare two values.

Comparison operators always return true or false.

Operator Meaning
== Equal value
=== Equal value and type
!= Not equal value
!== Not equal value or type

>                                          Greater than
>
> < Less than
> = Greater than or equal
> <= Less than or equal

# LOGICAL OPERATORS

Logical operators combine or reverse conditions
There are three major ones;

- And (&&)
  it returns true when BOTH conditions are true
- Or (||)
  it returns true when AT LEAST ONE condition is true.
- Not (!)
  it reverses a boolean value

### _Expressions_

An expression is a piece of code that produces a value

e.g;
10 + 5
age >= 18
"Hello " + "Luna"
