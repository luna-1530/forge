# **_NUMBERS, MATH AND NUMERIC UTILITIES_**

# These are built-in Math methods in JavaScript. They help us perform mathematical operations without having to write all the calculations ourselves.

Math.round() : Rounds a number to the nearest whole number.
Math.floor() : Always rounds a number DOWN to the nearest whole number.
Math.ceil() : Always rounds a number UP to the nearest whole number.
Math.trunc() : Removes the decimal part without rounding.
Math.abs() : Returns the absolute value of a number.
In simple English, it removes the negative sign.
Math.max() : Returns the largest number from a group of numbers.
Math.min() : Returns the smallest number from a group of numbers.
Math.sqrt() : Calculates the square root of a number.
Math.random() : Generates a random decimal number greater than or equal to 0 but less than 1.

_How do you generate random whole numbers?_
This is where we combine Math.random() with Math.floor().

Random number between 0 and 9:
console.log(Math.floor(Math.random() \* 10));

Random number between 1 and 10:
console.log(Math.floor(Math.random() \* 10) + 1);

Random number between 1 and 100:
console.log(Math.floor(Math.random() \* 100) + 1);

Understanding the formula
Math.floor(Math.random() \* max) + min

For a random integer between 1 and 6:
let dice = Math.floor(Math.random() \* 6) + 1;

console.log(dice);

You can use this to create:

- Dice games 🎲
- Number guessing games.
- Random quiz questions.
- Random password practice (though Math.random isn't secure enough for real passwords).
- Lottery-style simulations.

# Number.isInteger() - checks for whole numbers

# Number.isFinite() - checks for finite numbers

## What is floating-point precision?

A floating-point number is a number that contains a decimal point.

### The floating-point problem

Look at this:
console.log(0.1 + 0.2);

You might expect:
0.3

But JavaScript gives you:
0.30000000000000004

HUHHH?! 😭

_Why?_
The reason: Binary representation
Computers don't store numbers in the same decimal system we use every day.

We use the decimal system (base 10).

Computers represent numbers using binary (base 2).

Some decimal fractions cannot be represented exactly using a finite number of binary digits.

For example:

- 0.5 can be represented exactly in binary.
- 0.25 can be represented exactly.
- 0.1 cannot be represented exactly.
- 0.2 cannot be represented exactly.
  So JavaScript stores extremely close approximations of certain decimal numbers.

When you add those approximations, you sometimes see a tiny precision error.

This is called floating-point precision error.

#### Why does this matter when handling money?

Imagine you're building an online shopping application.

A customer buys:
Product Price
Shirt ₦2,500.50
Trousers ₦4,000.25
Bag ₦3,500.10
Let's calculate the total.
let shirt = 2500.50;
let trousers = 4000.25;
let bag = 3500.10;

let total = shirt + trousers + bag;

console.log(total);

For some decimal combinations, JavaScript may produce a result with tiny floating-point inaccuracies.

Now imagine you're building a payment application.

You don't want calculations that occasionally produce inaccurate monetary amounts.

Even tiny errors can accumulate across many calculations.

This is why developers use special techniques when handling money.

##### Solution: Work with the smallest currency unit

This is one of the most useful techniques.

Instead of storing money in naira with decimal places, store it in kobo.

Remember:

₦1 = 100 kobo.

So:
Naira Kobo
₦10 1,000
₦50 5,000
₦100 10,000
₦250.50 25,050
₦1,500.75 150,075
Instead of:
let price = 250.50;

You write:
let priceInKobo = 25050;

Now your calculations use whole numbers!
Example: Shopping cart
let shirt = 250000;
let trousers = 400000;
let bag = 350000;

let total = shirt + trousers + bag;

console.log(total);

Output:
1000000

Remember, these values are in kobo.

To convert back to naira:
let totalInNaira = total / 100;

console.log(totalInNaira);

Output:
10000

Much cleaner!

Important: Integer arithmetic is exact as long as the values and results stay within JavaScript's safe integer range (Number.MAX_SAFE_INTEGER).

# Solution: Use toFixed()

Another method you'll encounter is toFixed().

It formats a number to a specified number of decimal places.

Example:
let price = 2500.56789;

console.log(price.toFixed(2));

Output:
2500.57

Another example:
let amount = 45.5;

console.log(amount.toFixed(2));

Output:
45.50

Notice something important:

toFixed() returns a string, not a number.

Let's confirm:
let result = amount.toFixed(2);

console.log(typeof result);

Output:
string

If you need a number afterward:
let result = Number(amount.toFixed(2));

But be careful: toFixed() is primarily a formatting method. It does not solve the underlying floating-point precision problem.

## Solution: Use a money-handling library

When you eventually build serious financial applications, you may encounter libraries designed specifically for money calculations.

Some examples include:

- Dinero.js
- decimal.js
  These help developers handle precise monetary calculations, rounding and currency operations.

You don't need them just yet, but remember that they exist.
