---
title: MDN — number
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Functions/number
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea13769bbc1c0d720899fdd70f867963fb05d200f87c66da8918ac061148b83a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — number

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Functions/number) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/reference/functions/number/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/reference/functions/number/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `xpath-function`

## Reference text

The `number` function converts an object to a number and returns the number.

## Syntax

```plain
number( [object] )
```

### Parameters

- `object` (optional)
  - : The object to be converted to a number. If this argument is omitted, the current context node will be used.

### Return value

The resulting number after converting the object.

## Description

- Strings are converted to a number by stripping the leading whitespace in the string before the number and ignoring whitespace after the number. If the string does not match this pattern, then the string is converted to NaN.
- Boolean true is converted to 1. False is converted to 0.
- A node-set is first converted to a string as if by a call to the [string()](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Functions/string) function and then converted in the same way as a string argument.
- An object of a type other than the four basic types is converted to a number in a way that is dependent on that type.

## Specifications

[XPath 1.0 4.4](https://www.w3.org/TR/xpath-10/#function-number)

## Gecko support

Supported.
