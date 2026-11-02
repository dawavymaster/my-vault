---
title: 'MDN — SyntaxError: setter functions must have one argument'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Setter_one_argument
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab15bf51dc922cf6e0a3d5328736cff71d8956e99fcf872f85230e6dcaeab152
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — SyntaxError: setter functions must have one argument

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) · [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) · [set](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Setter_one_argument) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/setter_one_argument/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/setter_one_argument/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "setter functions must have one argument" occurs when a [setter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) is declared and the parameter list is not consisted of exactly one formal parameter.

## Message

```plain
SyntaxError: Setter must have exactly one formal parameter. (V8-based)
SyntaxError: Setter function argument must not be a rest parameter (V8-based)
SyntaxError: setter functions must have one argument (Firefox)
SyntaxError: Unexpected token ','. setter functions must have one parameter. (Safari)
SyntaxError: Unexpected token '...'. Expected a parameter pattern or a ')' in parameter list. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The [`set`](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) property syntax looks like a function, but it is stricter and not all function syntax is allowed. A setter is always invoked with exactly one argument, so defining it with any other number of parameters is likely an error. This parameter can be [destructured](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) or have a [default value](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md), but it cannot be a [rest parameter](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md).

Note that this error only applies to property setters using the `set` syntax. If you define the setter using [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md), etc., the setter is defined as a normal function, although it's likely still an error if the setter expects any other number of arguments, as it will be called with exactly one.

## Examples

### Invalid cases

```js-nolint example-bad
const obj = {
  set value() {
    this._value = Math.random();
  },
};
```

### Valid cases

```js example-good
// You must declare one parameter, even if you don't use it
const obj = {
  set value(_ignored) {
    this._value = Math.random();
  },
};

// You can also declare a normal method instead
const obj = {
  setValue() {
    this._value = Math.random();
  },
};
```

## See also

- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [`set`](Web-JavaScript-Reference-Functions-set--6ec7912b06.md)
