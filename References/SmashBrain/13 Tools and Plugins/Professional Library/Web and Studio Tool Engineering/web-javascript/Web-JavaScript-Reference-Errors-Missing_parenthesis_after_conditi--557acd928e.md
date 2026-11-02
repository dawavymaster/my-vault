---
title: 'MDN — SyntaxError: missing ) after condition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Missing_parenthesis_after_condition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f01655ad3dbc668ba9d23f7184b6d7593e3cb52c30af216fa384023f7119eda4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — SyntaxError: missing ) after condition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making decisions in your code — conditionals](../learn_web_development/Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) · [if...else](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Missing_parenthesis_after_condition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/missing_parenthesis_after_condition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/missing_parenthesis_after_condition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "missing ) after condition" occurs when there is an error with
how an
[`if`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)
condition is written. It must appear in parenthesis after the `if` keyword.

## Message

```plain
SyntaxError: missing ) after condition (Firefox)
SyntaxError: Unexpected token '{'. Expected ')' to end an 'if' condition. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

There is an error with how an
[`if`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)
condition is written. In any programming language, code needs to make decisions and
carry out actions accordingly depending on different inputs. The if statement executes a
statement if a specified condition is truthy. In JavaScript, this condition must appear
in parenthesis after the `if` keyword, like this:

```js
if (condition) {
  // do something if the condition is true
}
```

## Examples

### Missing parenthesis

It might just be an oversight, carefully check all you parenthesis in your code.

```js-nolint example-bad
if (Math.PI < 3 {
  console.log("wait what?");
}

// SyntaxError: missing ) after condition
```

To fix this code, you would need to add a parenthesis that closes the condition.

```js example-good
if (Math.PI < 3) {
  console.log("wait what?");
}
```

### Misused is keyword

If you are coming from another programming language, it is also easy to add keywords
that don't mean the same or have no meaning at all in JavaScript.

```js-nolint example-bad
if (done is true) {
 console.log("we are done!");
}

// SyntaxError: missing ) after condition
```

Instead you need to use a correct [comparison operator](Web-JavaScript-Reference-Operators--acb6be4d83.md).
For example:

```js
if (done === true) {
  console.log("we are done!");
}
```

Or even better:

```js example-good
if (done) {
  console.log("we are done!");
}
```

## See also

- [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)
- [Relational operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
- [Learn: Making decisions in your code — conditionals](../learn_web_development/Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
