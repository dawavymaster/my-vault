---
title: MDN — continue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f57de85b9b8274aea4ff3898237326e09c59021a0ded470c1f4e730b50fdcd0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
---

# MDN — continue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) · [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md) · [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) · [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/continue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/continue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.continue`

## Reference text

The **`continue`** statement terminates execution of the statements in the current iteration of the current or labeled loop, and continues execution of the loop with the next iteration.

[MDN InteractiveExample — JavaScript Demo: continue statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue)

```js interactive-example
let text = "";

for (let i = 0; i < 10; i++) {
  if (i === 3) {
    continue;
  }
  text += i;
}

console.log(text);
// Expected output: "012456789"
```

## Syntax

```js-nolint
continue;
continue label;
```

- `label` *[optional]*
  - : Identifier associated with the label of the statement.

## Description

In contrast to the [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) statement, `continue` does not terminate the execution of the loop entirely, but instead:

- In a [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) or [do...while](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/do///while) loop, it jumps back to the condition.
- In a [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop, it jumps to the update expression.
- In a [for...in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///in), [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of), or [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of) loop, it jumps to the next iteration.

The `continue` statement can include an optional label that allows the program to jump to the next iteration of a labeled loop statement instead of the innermost loop. In this case, the `continue` statement needs to be nested within this labeled statement.

A `continue` statement, with or without a following label, cannot be used at the top level of a script, module, function's body, or [static initialization block](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md), even when the function or class is further contained within a loop.

## Examples

### Using continue with while

The following example shows a [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) loop that has a `continue` statement that executes when the value of `i` is 3. Thus, `n` takes on the values 1, 3, 7, and 12.

```js
let i = 0;
let n = 0;

while (i < 5) {
  i++;

  if (i === 3) {
    continue;
  }

  n += i;
}
```

### Using continue with a label

In the following example, a statement labeled `checkIAndJ` contains a statement labeled `checkJ`. If `continue` is encountered, the program continues at the top of the `checkJ` statement. Each time `continue` is encountered, `checkJ` reiterates until its condition returns false. When false is returned, the remainder of the `checkIAndJ` statement is completed.

If `continue` had a label of `checkIAndJ`, the program would continue at the top of the `checkIAndJ` statement.

```js
let i = 0;
let j = 8;

checkIAndJ: while (i < 4) {
  console.log(`i: ${i}`);
  i += 1;

  checkJ: while (j > 4) {
    console.log(`j: ${j}`);
    j -= 1;

    if (j % 2 === 0) continue;
    console.log(`${j} is odd.`);
  }
  console.log(`i = ${i}`);
  console.log(`j = ${j}`);
}
```

Output:

```plain
i: 0

// start checkJ
j: 8
7 is odd.
j: 7
j: 6
5 is odd.
j: 5
// end checkJ

i = 1
j = 4

i: 1
i = 2
j = 4

i: 2
i = 3
j = 4

i: 3
i = 4
j = 4
```

### Unsyntactic continue statements

`continue` cannot be used within loops across function boundaries.

```js-nolint example-bad
for (let i = 0; i < 10; i++) {
  (() => {
    continue; // SyntaxError: Illegal continue statement: no surrounding iteration statement
  })();
}
```

When referencing a label, the labeled statement must contain the `continue` statement.

```js-nolint example-bad
label: for (let i = 0; i < 10; i++) {
  console.log(i);
}

for (let i = 0; i < 10; i++) {
  continue label; // SyntaxError: Undefined label 'label'
}
```

The labeled statement must be a loop.

```js-nolint example-bad
label: {
  for (let i = 0; i < 10; i++) {
    continue label; // SyntaxError: Illegal continue statement: 'label' does not denote an iteration statement
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue)

## See also

- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md)
- [label](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
