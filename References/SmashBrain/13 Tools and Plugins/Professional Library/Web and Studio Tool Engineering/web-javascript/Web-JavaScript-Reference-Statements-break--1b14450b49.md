---
title: MDN — break
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 666cc1a5336f7798f903bbff07f92cce9f737b54ec68e75b3011c5377bd2b295
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — break

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [Statements and declarations](Web-JavaScript-Reference-Statements--1d62880966.md) · [Block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) · [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md) · [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) · [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/break/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/break/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.break`

## Reference text

The **`break`** statement terminates the current loop or [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md) statement and transfers program control to the statement following the terminated statement. It can also be used to jump past a [labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) when used within that labeled statement.

[MDN InteractiveExample — JavaScript Demo: break statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break)

```js interactive-example
let i = 0;

while (i < 6) {
  if (i === 3) {
    break;
  }
  i += 1;
}

console.log(i);
// Expected output: 3
```

## Syntax

```js-nolint
break;
break label;
```

- `label` *[optional]*
  - : Identifier associated with the label of the statement to break to. If the `break` statement is not nested within a loop or [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md), then the label identifier is required.

## Description

When `break;` is encountered, the program breaks out of the innermost `switch` or [looping](Web-JavaScript-Reference-Statements--1d62880966.md) statement and continues executing the next statement after that.

When `break label;` is encountered, the program breaks out of the statement labeled with `label` and continues executing the next statement after that. The `break` statement needs to be nested within the referenced label. The labeled statement can be any statement (commonly a [block](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) statement); it does not have to be another loop statement.

A `break` statement, with or without a following label, cannot be used at the top level of a script, module, function's body, or [static initialization block](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md), even when the function or class is further contained within a loop.

## Examples

### break in while loop

The following function has a `break` statement that terminates the [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) loop when `i` is 3, and then returns the value `3 * x`.

```js
function testBreak(x) {
  let i = 0;

  while (i < 6) {
    if (i === 3) {
      break;
    }
    i += 1;
  }

  return i * x;
}
```

### break in switch statements

The following code has a `break` statement that terminates the [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md) statement when a case is matched and the corresponding code has run.

```js
const food = "sushi";

switch (food) {
  case "sushi":
    console.log("Sushi is originally from Japan.");
    break;
  case "pizza":
    console.log("Pizza is originally from Italy.");
    break;
  default:
    console.log("I have never heard of that dish.");
    break;
}
```

### break in labeled blocks

The following code uses `break` statements with labeled blocks. By using `break outerBlock`, control is transferred to the end of the block statement marked as `outerBlock`.

```js
outerBlock: {
  innerBlock: {
    console.log("1");
    break outerBlock; // breaks out of both innerBlock and outerBlock
    console.log(":-("); // skipped
  }
  console.log("2"); // skipped
}
```

### Unsyntactic break statements

A `break` statement must be nested within any label it references. The following code also uses `break` statements with labeled blocks, but generates a syntax error because its `break` statement references `block2` but it's not nested within `block2`.

```js-nolint example-bad
block1: {
  console.log("1");
  break block2; // SyntaxError: label not found
}

block2: {
  console.log("2");
}
```

Syntax errors are also generated in the following code examples which use `break` statements within functions that are nested within a loop, or labeled block that the `break` statements are intended to break out of.

```js-nolint example-bad
function testBreak(x) {
  let i = 0;

  while (i < 6) {
    if (i === 3) {
      (() => {
        break;
      })();
    }
    i += 1;
  }

  return i * x;
}

testBreak(1); // SyntaxError: Illegal break statement
```

```js-nolint example-bad
block1: {
  console.log("1");
  (() => {
    break block1; // SyntaxError: Undefined label 'block1'
  })();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break)

## See also

- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md)
- [label](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
- [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md)
