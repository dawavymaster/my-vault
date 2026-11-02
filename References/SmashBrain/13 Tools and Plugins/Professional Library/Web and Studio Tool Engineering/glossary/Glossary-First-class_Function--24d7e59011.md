---
title: MDN — First-class function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52bf7a9c628e754391e976b721c1d64f16fd730cfd5e2a29550780d000412bba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — First-class function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/first-class_function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/first-class_function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A programming language is said to have **First-class functions** when functions in that language are treated like any other variable. For example, in such a language, a function can be passed as an argument to other functions, can be returned by another function and can be assigned as a value to a variable.

## Examples

### Assigning a function to a variable

```js
const foo = () => {
  console.log("foobar");
};
foo(); // Invoke it using the variable
// foobar
```

We assigned an _Anonymous Function_ to a [Variable](https://developer.mozilla.org/en-US/docs/Glossary/Variable), then we used that variable to invoke the function by adding parentheses `()` at the end.

> [!NOTE]
> Even if your function was named, you can use the variable name to invoke it. Naming it will be helpful when debugging your code. _But it won't affect the way we invoke it._

### Passing a function as an argument

```js
function sayHello() {
  return "Hello, ";
}
function greeting(helloMessage, name) {
  console.log(helloMessage() + name);
}
// Pass `sayHello` as an argument to `greeting` function
greeting(sayHello, "JavaScript!");
// Hello, JavaScript!
```

We are passing our `sayHello()` function as an argument to the `greeting()` function, this explains how we are treating the function as a value.

> [!NOTE]
> The function that we pass as an argument to another function is called a _[callback function](https://developer.mozilla.org/en-US/docs/Glossary/callback%20function)_. _`sayHello()` is a callback function._

### Returning a function

```js
function sayHello() {
  return () => {
    console.log("Hello!");
  };
}
```

In this example, we are returning a function from another function - _We can return a function because functions in JavaScript are treated as values._

> [!NOTE]
> A function that returns a function or takes other functions as arguments is called a _higher-order function_.

## See also

- [First-class functions](https://en.wikipedia.org/wiki/First-class_function) on Wikipedia
- Related glossary terms:
  - [Callback function](https://developer.mozilla.org/en-US/docs/Glossary/Callback%20function)
  - [Function](Glossary-Function--85371a7081.md)
  - [Variable](https://developer.mozilla.org/en-US/docs/Glossary/Variable)
