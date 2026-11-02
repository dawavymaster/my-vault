---
title: 'MDN — SyntaxError: invalid regular expression flag "x"'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_regexp_flag
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ce321a65313de952d8bffcdce2fa56383fbc0e8214dfc3c23620ffdac0f9ec7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — SyntaxError: invalid regular expression flag "x"

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [RegExp.prototype.unicodeSets](Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_regexp_flag) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_regexp_flag/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_regexp_flag/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid regular expression flag" occurs when the flags in a regular expression contain any flag that is not one of: `d`, `g`, `i`, `m`, `s`, `u`, `v`, or `y`. It may also be raised if the expression contains more than one instance of a valid flag, or when the [`u`](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) and [`v`](Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md) flags are used together.

## Message

```plain
SyntaxError: Invalid flags supplied to RegExp constructor 'x' (V8-based)
SyntaxError: Invalid regular expression flags (V8-based)
SyntaxError: invalid regular expression flag x (Firefox)
SyntaxError: Invalid flags supplied to RegExp constructor. (Safari)
SyntaxError: Invalid regular expression: invalid flags (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The regular expression contains invalid flags, or valid flags have been used more than once in the expression.

The valid (allowed) flags are `d`, `g`, `i`, `m`, `s`, `u`, `v`, and `y`. They are introduced in more detail in [Regular expressions > Advanced searching with flags](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md).

The [`u`](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) and [`v`](Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md) flags are mutually exclusive, so they cannot be used together. You can read the references to understand what their behavior differences are.

## Examples

In a regular expression literal, which consists of a pattern enclosed between slashes, the flags are defined after the second slash.
Regular expression flags can be used separately or together in any order.
This syntax shows how to declare the flags using the regular expression literal:

```js
const re = /pattern/flags;
```

They can also be defined in the constructor function of the [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) object (second parameter):

```js
const re = new RegExp("pattern", "flags");
```

Here is an example showing use of only correct flags.

```js example-good
/foo/g;
/foo/gims;
/foo/uy;
```

Below is an example showing the use of some invalid flags `b`, `a` and `r`:

```js example-bad
/foo/bar;

// SyntaxError: invalid regular expression flag "b"
```

The code below is incorrect, because `W`, `e` and `b` are not valid flags.

```js example-bad
const obj = {
  url: /docs/Web,
};

// SyntaxError: invalid regular expression flag "W"
```

An expression containing two slashes is interpreted as a regular expression literal.
Most likely the intent was to create a string literal, using single or double quotes as shown below:

```js example-good
const obj = {
  url: "/docs/Web",
};
```

## See also

- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) guide
