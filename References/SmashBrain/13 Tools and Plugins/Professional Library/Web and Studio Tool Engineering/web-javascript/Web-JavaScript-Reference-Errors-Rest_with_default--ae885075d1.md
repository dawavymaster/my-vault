---
title: 'MDN — SyntaxError: rest parameter may not have a default'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Rest_with_default
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc0e817cd98607f707faf0fd54bba68025e847387bbf4fcb446ca096b998e830
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — SyntaxError: rest parameter may not have a default

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) · [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Rest_with_default) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/rest_with_default/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/rest_with_default/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "rest parameter may not have a default" occurs when a [rest parameter](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) has a [default value](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md). Because the rest parameter always creates an array, the default value would never apply.

## Message

```plain
SyntaxError: Rest parameter may not have a default initializer (V8-based)
SyntaxError: rest parameter may not have a default (Firefox)
SyntaxError: Unexpected token '='. Expected a ')' or a ',' after a parameter declaration. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

A [default parameter](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) gives a parameter a default value if the argument is not passed or passed as `undefined`. A [rest parameter](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) collects all the remaining arguments passed to the function and always creates an array. Therefore, it doesn't make sense to have a default value for a rest parameter.

## Examples

### Invalid cases

```js-nolint example-bad
function doSomething(...args = []) {}
```

### Valid cases

```js example-good
function doSomething(...args) {
  // args is always an array
}
```

## See also

- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)
- [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)
