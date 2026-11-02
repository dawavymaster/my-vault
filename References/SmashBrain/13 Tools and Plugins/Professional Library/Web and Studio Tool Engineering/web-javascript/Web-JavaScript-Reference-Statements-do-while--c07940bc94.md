---
title: MDN — do...while
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8467ec57875c524180f6a790f73f5219d3b27e0873e93df26213f4e793a465c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
---

# MDN — do...while

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Statements and declarations](Web-JavaScript-Reference-Statements--1d62880966.md) · [Block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) · [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) · [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/do...while/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/do...while/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.do_while`

## Reference text

The **`do...while`** statement creates a loop that executes a specified statement as long as the test condition evaluates to true. The condition is evaluated after executing the statement, resulting in the specified statement executing at least once.

[MDN InteractiveExample — JavaScript Demo: do...while statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)

```js interactive-example
let result = "";
let i = 0;

do {
  i += 1;
  result += i;
} while (i < 5);

console.log(result);
// Expected output: "12345"
```

## Syntax

```js-nolint
do
  statement
while (condition);
```

- `statement`
  - : A statement that is executed at least once and re-executed as long as the condition evaluates to true. You can use a [block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) to execute multiple statements.
- `condition`
  - : An expression evaluated _after_ each pass through the loop. If this condition [evaluates to true](https://developer.mozilla.org/en-US/docs/Glossary/Truthy), `statement` is re-executed. When condition [evaluates to false](../glossary/Glossary-Falsy--3d39aa8cb9.md), execution continues with the statement after the `do...while` loop.

## Description

Like other looping statements, you can use [control flow statements](Web-JavaScript-Reference-Statements--1d62880966.md) inside `statement`:

- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) stops `statement` execution and goes to the first statement after the loop.
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md) stops `statement` execution and re-evaluates `condition`.

The `do...while` statement syntax requires a semicolon at the end, but the [automatic semicolon insertion](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) process may insert one for you if the lack of a semicolon results in invalid syntax.

## Examples

### Using do...while

In the following example, the `do...while` loop iterates at least once and
reiterates until `i` is no longer less than 5.

```js
let result = "";
let i = 0;
do {
  i += 1;
  result += `${i} `;
} while (i > 0 && i < 5);
// Despite i === 0 this will still loop as it starts off without the test

console.log(result);
```

### Using false as do...while condition

Because the statement is always executed once, `do...while (false)` is the same as executing the statement itself. This is a common idiom in C-like languages, which allows you to use `break` to break out of branching logic early.

```js
do {
  if (!user.loggedIn) {
    console.log("You are not logged in");
    break;
  }
  const friends = user.getFriends();
  if (!friends.length) {
    console.log("No friends found");
    break;
  }
  for (const friend of friends) {
    handleFriend(friend);
  }
} while (false);
// The rest of code
```

In JavaScript, there are some alternatives, such as using a [labeled block statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) with `break`:

```js
handleFriends: {
  if (!user.loggedIn) {
    console.log("You are not logged in");
    break handleFriends;
  }
  const friends = user.getFriends();
  if (!friends.length) {
    console.log("No friends found");
    break handleFriends;
  }
  for (const friend of friends) {
    handleFriend(friend);
  }
}
```

Or using a function:

```js
function handleFriends() {
  if (!user.loggedIn) {
    console.log("You are not logged in");
    return;
  }
  const friends = user.getFriends();
  if (!friends.length) {
    console.log("No friends found");
    return;
  }
  for (const friend of friends) {
    handleFriend(friend);
  }
}
```

### Using an assignment as a condition

In some cases, it can make sense to use an assignment as a condition, such as this:

```js
do {
  // …
} while ((match = regexp.exec(str)));
```

But when you do, there are readability tradeoffs. The [`while`](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) documentation has a [Using an assignment as a condition](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) section with our recommendations.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)

## See also

- [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md)
- [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md)
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md)
