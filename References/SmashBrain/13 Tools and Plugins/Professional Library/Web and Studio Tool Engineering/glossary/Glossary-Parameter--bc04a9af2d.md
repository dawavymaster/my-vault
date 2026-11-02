---
title: MDN — Parameter
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Parameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0308437a1cbe1f613568ac5019e977631b0f0855b6d508099b5430bc7766e81a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — Parameter

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [function expression](../web-javascript/Web-JavaScript-Reference-Operators-function--a458c48745.md) · [function](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Parameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/parameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/parameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Parameters** are named variables declared as part of a [function](Glossary-Function--85371a7081.md). They are used to reference the [arguments](https://developer.mozilla.org/en-US/docs/Glossary/argument) passed into the function.

For example:

```js
const argument1 = "Web";
const argument2 = "Development";
example(argument1, argument2); // passing two arguments

// This function takes two values
function example(parameter1, parameter2) {
  console.log(parameter1); // Output = "Web"
  console.log(parameter2); // Output = "Development"
}
```

There are two kinds of parameters:

- input parameters
  - : the most common kind; they pass values into functions. Depending on the programming language, input parameters can be passed in several ways (e.g., call-by-value, call-by-address, call-by-reference).
- output/return parameters
  - : primarily return multiple values from a function, but are not recommended since they cause confusion

## Parameters versus arguments

Note the difference between _parameters_ and _arguments_:

- Function parameters are the names listed in the function's definition.
- Function [arguments](https://developer.mozilla.org/en-US/docs/Glossary/argument) are the real values passed to the function.
- Parameters are initialized to the values of the arguments supplied.

## See also

- [Difference between _parameters_ and _arguments_](https://en.wikipedia.org/wiki/Parameter_(computer_programming)#Parameters_and_arguments)
- [Function declaration](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [Function expression](../web-javascript/Web-JavaScript-Reference-Operators-function--a458c48745.md)
- Related glossary terms:
  - [Function](Glossary-Function--85371a7081.md)
  - [Argument](https://developer.mozilla.org/en-US/docs/Glossary/Argument)
