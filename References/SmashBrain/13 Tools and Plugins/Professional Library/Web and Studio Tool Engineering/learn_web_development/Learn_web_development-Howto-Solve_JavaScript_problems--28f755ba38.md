---
title: MDN — Solve common JavaScript problems
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_JavaScript_problems
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bccbdc4b2560c8e3df1ff07dabb97bb80cbb2a32d456d13ecd4ef4a89dd67354
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1787
---

# MDN — Solve common JavaScript problems

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Arrays](Learn_web_development-Core-Scripting-Arrays--253689d414.md) · [Build your own function](Learn_web_development-Core-Scripting-Build_your_own_function--1cca32fbbf.md) · [Making decisions in your code — conditionals](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md) · [DOM scripting introduction](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md) · [JavaScript debugging and error handling](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md) · [Event bubbling](Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_JavaScript_problems) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_javascript_problems/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_javascript_problems/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

The following links point to solutions to common problems you may encounter when writing JavaScript.

## Common beginner's mistakes

### Correct spelling and casing

If your code doesn't work and/or the browser complains that something is undefined, check that you've spelled all your variable names, function names, etc. correctly.

Some common built-in browser functions that cause problems are:

| Correct                    | Wrong                     |
| -------------------------- | ------------------------- |
| `getElementsByTagName()`   | `getElementByTagName()`   |
| `getElementsByName()`      | `getElementByName()`      |
| `getElementsByClassName()` | `getElementByClassName()` |
| `getElementById()`         | `getElementsById()`       |

### Semicolon position

You need to make sure you don't place any semicolons incorrectly. For example:

| Correct                     | Wrong                       |
| --------------------------- | --------------------------- |
| `elem.style.color = 'red';` | `elem.style.color = 'red;'` |

### Functions

There are a number of things that can go wrong with functions.

One of the most common errors is to declare the function, but not call it anywhere. For example:

```js
function myFunction() {
  alert("This is my function.");
}
```

This code won't do anything unless you call it with the following statement:

```js
myFunction();
```

#### Function scope

Remember that [functions have their own scope](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md) — you can't access a variable value set inside a function from outside the function, unless you declared the variable globally (i.e., not inside any functions), or [return the value](Learn_web_development-Core-Scripting-Return_values--745065a553.md) from the function.

#### Running code after a return statement

Remember also that when you return from a function, the JavaScript interpreter exits the function — no code after the return statement will run.

In fact, some browsers (like Firefox) will give you an error message in the developer console if you have code after a return statement. Firefox gives you "unreachable code after return statement".

### Object notation versus normal assignment

When you assign something normally in JavaScript, you use a single equals sign, e.g.:

```js
const myNumber = 0;
```

With [Objects](Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md), however, you need to take care to use the correct syntax. The object must be surrounded by curly braces, member names must be separated from their values using colons, and members must be separated by commas. For example:

```js
const myObject = {
  name: "Chris",
  age: 38,
};
```

## Basic definitions

- [What is JavaScript?](Learn_web_development-Core-Scripting-What_is_JavaScript--0be1cbd78e.md)
- [What is a variable?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md)
- [What are strings?](Learn_web_development-Core-Scripting-Strings--989374960d.md)
- [What is an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)
- [What is a loop?](Learn_web_development-Core-Scripting-Loops--4f80ca77d9.md)
- [What is a function?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [What is an event?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [What is an object?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [What is JSON?](Learn_web_development-Core-Scripting-JSON--c6c4036b1b.md)
- [What is a web API?](Learn_web_development-Extensions-Client-side_APIs-Introduction--4f798bb133.md)
- [What is the DOM?](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md)

## Basic use cases

### General

- [How do you add JavaScript to your page?](Learn_web_development-Core-Scripting-What_is_JavaScript--0be1cbd78e.md)
- [How do you add comments to JavaScript code?](Learn_web_development-Core-Scripting-What_is_JavaScript--0be1cbd78e.md)

### Variables

- [How do you declare a variable?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md)
- [How do you initialize a variable with a value?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md)
- [How do you update a variable's value?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md) (also see [Assignment operators](Learn_web_development-Core-Scripting-Math--3066a47384.md))
- [What data types can values have in JavaScript?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md)
- [What does 'loosely typed' mean?](Learn_web_development-Core-Scripting-Variables--f0ad7c4415.md)

### Math

- [What types of number do you have to deal with in web development?](Learn_web_development-Core-Scripting-Math--3066a47384.md)
- [How do you do basic math in JavaScript?](Learn_web_development-Core-Scripting-Math--3066a47384.md)
- [What is operator precedence, and how is it handled in JavaScript?](Learn_web_development-Core-Scripting-Math--3066a47384.md)
- [How do you increment and decrement values in JavaScript?](Learn_web_development-Core-Scripting-Math--3066a47384.md)
- [How do you compare values in JavaScript?](Learn_web_development-Core-Scripting-Math--3066a47384.md) (e.g., to see which one is bigger, or to see if one value is equal to another).

### Strings

- [How do you create a string in JavaScript?](Learn_web_development-Core-Scripting-Strings--989374960d.md)
- [Do you have to use single quotes or double quotes?](Learn_web_development-Core-Scripting-Strings--989374960d.md)
- [How do you join strings together?](Learn_web_development-Core-Scripting-Strings--989374960d.md)
- [Can you join strings and numbers together?](Learn_web_development-Core-Scripting-Strings--989374960d.md)
- [How do you find the length of a string?](Learn_web_development-Core-Scripting-Useful_string_methods--260af768c7.md)
- [How do you find what character is at a certain position in a string?](Learn_web_development-Core-Scripting-Useful_string_methods--260af768c7.md)
- [How do you find and extract a specific substring from a string?](Learn_web_development-Core-Scripting-Useful_string_methods--260af768c7.md)
- [How do you change the case of a string?](Learn_web_development-Core-Scripting-Useful_string_methods--260af768c7.md)
- [How do you replace one specific substring with another?](Learn_web_development-Core-Scripting-Useful_string_methods--260af768c7.md)

### Arrays

- [How do you create an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)
- [How do you access and modify the items in an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md) (this includes multidimensional arrays)
- [How do you find the length of an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)
- [How do you add items to an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)
- [How do you remove items from an array?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)
- [How do you split a string into array items, or join array items into a string?](Learn_web_development-Core-Scripting-Arrays--253689d414.md)

### Debugging JavaScript

- [What are the basic types of error?](Learn_web_development-Core-Scripting-What_went_wrong--40d21a2de1.md)
- [What are browser developer tools, and how do you access them?](Learn_web_development-Howto-Tools_and_setup-What_are_browser_deve--e83213743c.md)
- [How do you log a value to the JavaScript console?](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md)
- [How do you use breakpoints and other JavaScript debugging features?](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md)

For more information on JavaScript debugging, see [JavaScript debugging and error handling](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md). Also, see [Other common errors](Learn_web_development-Core-Scripting-What_went_wrong--40d21a2de1.md) for a description of common errors.

### Making decisions in code

- [How do you execute different blocks of code, depending on a variable's value or other condition?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [How do you use if ...else statements?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [How do you nest one decision block inside another?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [How do you use AND, OR, and NOT operators in JavaScript?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [How do you conveniently handle a large number of choices for one condition?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [How do you use a ternary operator to make a quick choice between two options based on a true or false test?](Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)

### Looping/iteration

- [How do you run the same bit of code over and over again?](Learn_web_development-Core-Scripting-Loops--4f80ca77d9.md)
- [How do you exit a loop before the end if a certain condition is met?](Learn_web_development-Core-Scripting-Loops--4f80ca77d9.md)
- [How do you skip to the next iteration of a loop if a certain condition is met?](Learn_web_development-Core-Scripting-Loops--4f80ca77d9.md)
- [How do you use while and do...while loops?](Learn_web_development-Core-Scripting-Loops--4f80ca77d9.md)

## Intermediate use cases

### Functions

- [How do you find functions in the browser?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [What is the difference between a function and a method?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [How do you create your own functions?](Learn_web_development-Core-Scripting-Build_your_own_function--1cca32fbbf.md)
- [How do you run (call, or invoke) a function?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [What is an anonymous function?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [How do you specify parameters (or arguments) when invoking a function?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [What is function scope?](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md)
- [What are return values, and how do you use them?](Learn_web_development-Core-Scripting-Return_values--745065a553.md)

### Objects

- [How do you create an object?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [What is dot notation?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [What is bracket notation?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [How do you get and set the methods and properties of an object?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [What is `this`, in the context of an object?](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)
- [What is object-oriented programming?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--479b2f6a04.md)
- [What are constructors and instances, and how do you create them?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--479b2f6a04.md)

### JSON

- [How do you structure JSON data, and read it from JavaScript?](Learn_web_development-Core-Scripting-JSON--c6c4036b1b.md)
- [How do you convert a JSON object to a text string, and back again?](Learn_web_development-Core-Scripting-JSON--c6c4036b1b.md)

### Events

- [What are event handlers and how do you use them?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [What are inline event handlers?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [What does the `addEventListener()` function do, and how do you use it?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [What are event objects, and how do you use them?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [How do you prevent default event behavior?](Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [How do events fire on nested elements? (event propagation, also related — event bubbling and capturing)](Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md)
- [What is event delegation, and how does it work?](Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md)

### Object-oriented JavaScript

- [What are object prototypes?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md)
- [How do you add methods to the constructor?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md)
- [How do you create a new constructor that inherits its members from a parent constructor?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Clas--d534eddfca.md)
- [When should you use inheritance in JavaScript?](Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--479b2f6a04.md)

### Web APIs

- [How do you manipulate the DOM (e.g., adding or removing elements) using JavaScript?](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md)
