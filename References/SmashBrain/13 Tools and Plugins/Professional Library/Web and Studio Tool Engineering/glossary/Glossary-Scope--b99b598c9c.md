---
title: MDN — Scope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Scope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae1c8b1f8f99332d4286ccbaef0724d033810a373177945abba9442cb3bce2b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — Scope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [Value](Glossary-Value--1cf2e1a010.md) · [Block statement](../web-javascript/Web-JavaScript-Reference-Statements-block--f69bd40e47.md) · [class](../web-javascript/Web-JavaScript-Reference-Statements-class--d25325ef06.md) · [const](../web-javascript/Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [function](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Scope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **scope** is the current context of execution in which [values](Glossary-Value--1cf2e1a010.md) and expressions are "visible" or can be referenced. If a [variable](https://developer.mozilla.org/en-US/docs/Glossary/variable) or expression is not in the current scope, it will not be available for use. Scopes can also be layered in a hierarchy, so that child scopes have access to parent scopes, but not vice versa.

JavaScript has the following kinds of scopes:

- Global scope: The default scope for all code running in script mode.
- Module scope: The scope for code running in module mode.
- Function scope: The scope created with a [function](Glossary-Function--85371a7081.md).

In addition, identifiers declared with certain syntaxes, including [`let`](../web-javascript/Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](../web-javascript/Web-JavaScript-Reference-Statements-const--96a2e8d097.md), [`class`](../web-javascript/Web-JavaScript-Reference-Statements-class--d25325ef06.md), or (in strict mode) [`function`](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md), can belong to an additional scope:

- Block scope: The scope created with a pair of curly braces (a [block](../web-javascript/Web-JavaScript-Reference-Statements-block--f69bd40e47.md)).

A [function](Glossary-Function--85371a7081.md) creates a scope, so that (for example) a variable defined exclusively within the function cannot be accessed from outside the function or within other functions. For instance, the following is invalid:

```js example-bad
function exampleFunction() {
  const x = "declared inside function"; // x can only be used in exampleFunction
  console.log("Inside function");
  console.log(x);
}

console.log(x); // Causes error
```

However, the following code is valid due to the variable being declared outside the function, making it global:

```js example-good
const x = "declared outside function";

exampleFunction();

function exampleFunction() {
  console.log("Inside function");
  console.log(x);
}

console.log("Outside function");
console.log(x);
```

Blocks only scope `let` and `const` declarations, but not `var` declarations.

```js example-good
{
  var x = 1;
}
console.log(x); // 1
```

```js example-bad
{
  const x = 1;
}
console.log(x); // ReferenceError: x is not defined
```

## See also

- [Scope (computer science)](https://en.wikipedia.org/wiki/Scope_(computer_science)) on Wikipedia
- [Block scoping rules](../web-javascript/Web-JavaScript-Reference-Statements-block--f69bd40e47.md)
