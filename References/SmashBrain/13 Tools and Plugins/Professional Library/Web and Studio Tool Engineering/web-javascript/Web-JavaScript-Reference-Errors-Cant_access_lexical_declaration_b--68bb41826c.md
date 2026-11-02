---
title: 'MDN — ReferenceError: can''t access lexical declaration ''X'' before initialization'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_access_lexical_declaration_before_init
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72c72c6ad3320388cfd5f1c45c2874af90ee7fa5ac2d55929df2dbd3204e452b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — ReferenceError: can't access lexical declaration 'X' before initialization

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Hoisting](../glossary/Glossary-Hoisting--c501fe7e98.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md) · [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) · [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_access_lexical_declaration_before_init) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_access_lexical_declaration_before_init/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_access_lexical_declaration_before_init/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "can't access lexical declaration 'X' before initialization" occurs when a lexical variable was accessed before it was initialized.
This happens within any scope (global, module, function, or block) when [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md) or [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) variables are accessed before the place where they are declared is executed.

## Message

```plain
ReferenceError: Cannot access 'X' before initialization (V8-based)
ReferenceError: can't access lexical declaration 'X' before initialization (Firefox)
ReferenceError: Cannot access uninitialized variable. (Safari)
```

## Error type

[ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)

## What went wrong?

A lexical variable was accessed before it was initialized.
This happens within any scope (global, module, function, or block) when variables declared with [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md) or [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) are accessed before the place where they are declared has been executed.

Note that it is the execution order of access and variable declaration that matters, not the order in which the statements appear in the code.
For more information, see the description of [Temporal Dead Zone](Web-JavaScript-Reference-Statements-let--3f91581b25.md).

This issue does not occur for variables declared using `var`, because they are initialized with a default value of `undefined` when they are [hoisted](../glossary/Glossary-Hoisting--c501fe7e98.md).

This error can also occur in [cyclic imports](Web-JavaScript-Guide-Modules--92a75f8890.md) when a module uses a variable that depends on the module itself being evaluated.

## Examples

### Invalid cases

In this case, the variable `foo` is accessed before it is declared.
At this point foo has not been initialized with a value, so accessing the variable throws a reference error.

```js example-bad
function test() {
  // Accessing the 'const' variable foo before it's declared
  console.log(foo); // ReferenceError: foo is not initialized
  const foo = 33; // 'foo' is declared and initialized here using the 'const' keyword
}

test();
```

In this example, the imported variable `a` is accessed but is uninitialized, because the evaluation of `a.js` is blocked by the evaluation of the current module `b.js`.

```js example-bad
// -- a.js (entry module) --
import { b } from "./b.js";

export const a = 2;

// -- b.js --
import { a } from "./a.js";

console.log(a); // ReferenceError: Cannot access 'a' before initialization
export const b = 1;
```

### Valid cases

In the following example, we correctly declare a variable using the `const` keyword before accessing it.

```js example-good
function test() {
  // Declaring variable foo
  const foo = 33;
  console.log(foo); // 33
}
test();
```

In this example, the imported variable `a` is asynchronously accessed, so both modules are evaluated before the access to `a` occurs.

```js example-good
// -- a.js (entry module) --
import { b } from "./b.js";

export const a = 2;

// -- b.js --
import { a } from "./a.js";

setTimeout(() => {
  console.log(a); // 2
}, 10);
export const b = 1;
```

## See also

- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
