# **Introduction to JavaScript & Programming Fundamentals**

## WHAT IS JAVASCRIPT?

JS is a programming language for the web which is responsible for the interactive behaviour of the web.

## What are the three major frontend technologies and their responsibilities?

The three major frontend technologies and their responsibilities are;

1. HTML - structure
2. CSS - appearance and styling
3. JS - behaviour and functionality

## What's the difference between inline, internal and external JavaScript?

A. Inline JavaScript
<button onclick="alert('Hello!')">
Click Me
</button>

B. Internal JavaScript

<!DOCTYPE html>
<html>
<head>
    <title>JavaScript Day 1</title>
</head>
<body>

    <script>
        alert("Hello World!");
    </script>

</body>
</html>

C. External JavaScript

This is what we'll primarily use because it keeps our code organised.

Inside your HTML:

<script src="script.js"></script>

Your JavaScript goes inside script.js.

## What does console.log() do?

    Accesses the browser console	Accesses a property or method	Displays information in the console

### The log() method is specifically designed to display information in the developer console, not on the webpage.

#### What exactly is the browser console?

The browser console is a developer tool built into browsers like Chrome, Firefox and Edge.

It's used by developers to:

1. Debug code: Find and investigate errors.
2. Test JavaScript: Execute JavaScript commands directly.
3. Display information: View values and messages using console.log().
4. Identify errors: See what's preventing your code from working correctly.
5. Monitor execution: Observe what's happening while your application runs.
