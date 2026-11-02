---
title: 'MDN — SyntaxError: "use strict" not allowed in function with non-simple parameters'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Strict_non_simple_params
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c534c9cf548c54d95bf8689ce3742900d98a4decdd5f306bccc5ebd95f71a421
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — SyntaxError: "use strict" not allowed in function with non-simple parameters

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) · [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) · [Destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) · [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) · [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Strict_non_simple_params) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/strict_non_simple_params/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/strict_non_simple_params/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "`"use strict"` not allowed in function" occurs
when a `"use strict"` directive is used at the top of a function with
[default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md),
[rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md), or
[destructuring parameters](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md).

## Message

```plain
SyntaxError: Illegal 'use strict' directive in function with non-simple parameter list (V8-based)
SyntaxError: "use strict" not allowed in function with default parameter (Firefox)
SyntaxError: "use strict" not allowed in function with rest parameter (Firefox)
SyntaxError: "use strict" not allowed in function with destructuring parameter (Firefox)
SyntaxError: 'use strict' directive not allowed inside a function with a non-simple parameter list. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError).

## What went wrong?

A `"use strict"` directive is written at the top of a function that has one
of the following parameters:

- [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)
- [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)
- [Destructuring parameters](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)

A `"use strict"` directive is not allowed at the top of such functions per
the ECMAScript specification.

## Examples

### Function statement

In this case, the function `sum` has default parameters `a=1` and
`b=2`:

```js-nolint example-bad
function sum(a = 1, b = 2) {
  // SyntaxError: "use strict" not allowed in function with default parameter
  "use strict";
  return a + b;
}
```

If the function should be in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), and the
entire script or enclosing function is also okay to be in strict mode, you can move the
`"use strict"` directive outside of the function:

```js example-good
"use strict";
function sum(a = 1, b = 2) {
  return a + b;
}
```

### Function expression

A function expression can use yet another workaround:

```js-nolint example-bad
const sum = function sum([a, b]) {
  // SyntaxError: "use strict" not allowed in function with destructuring parameter
  "use strict";
  return a + b;
};
```

This can be converted to the following expression:

```js example-good
const sum = (function () {
  "use strict";
  return function sum([a, b]) {
    return a + b;
  };
})();
```

### Arrow function

If an arrow function needs to access the `this` variable, you can use the
arrow function as the enclosing function:

```js-nolint example-bad
const callback = (...args) => {
  // SyntaxError: "use strict" not allowed in function with rest parameter
  "use strict";
  return this.run(args);
};
```

This can be converted to the following expression:

```js example-good
const callback = (() => {
  "use strict";
  return (...args) => this.run(args);
})();
```

## See also

- [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)
- [function statement](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)
- [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)
- [Destructuring parameters](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)
