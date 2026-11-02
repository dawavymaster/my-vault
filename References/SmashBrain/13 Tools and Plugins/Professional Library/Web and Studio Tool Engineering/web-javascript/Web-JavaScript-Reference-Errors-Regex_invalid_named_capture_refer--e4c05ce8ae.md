---
title: 'MDN — SyntaxError: invalid named capture reference in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_named_capture_reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 927e906623c82767f23eae538eba7ce154e3ac1640fb030626d730fb1a027b15
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — SyntaxError: invalid named capture reference in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Named backreference: \k<name>](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md) · [Named capturing group: (?<name>...)](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_named_capture_reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_named_capture_reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_named_capture_reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid named capture reference in regular expression" occurs when a regular expression pattern contains a [named backreference](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md) that does not refer to a [named capture group](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) before it. The similar error message "invalid named reference in regular expression" is thrown when the sequence `\k` is encountered but is not followed by `<`.

## Message

```plain
SyntaxError: Invalid regular expression: /\k<x>/u: Invalid named capture referenced (V8-based)
SyntaxError: invalid named capture reference in regular expression (Firefox)
SyntaxError: Invalid regular expression: invalid \k<> named backreference (Safari)

SyntaxError: Invalid regular expression: /\k/u: Invalid named reference (V8-based)
SyntaxError: invalid named reference in regular expression (Firefox)
SyntaxError: Invalid regular expression: invalid escaped character for Unicode pattern (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

You are using the escape sequence `\k` which is parsed as a [named backreference](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md), but the `\k` is either syntactically invalid or does not refer to a named capture group in the pattern.

`\k` only starts a named backreference when the pattern contains a [named capturing group](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) or when the pattern is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md); otherwise, it is an [identity escape](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) for the character `k`.

## Examples

### Invalid cases

```js example-bad
/\k<x>/u; // Does not refer to a named capture group
/(?<x>.+)\k<y>/u; // Does not refer to an existing named capture group
/(?<x>.+)\k{x}/u; // Invalid syntax
```

### Valid cases

```js example-good
/(?<x>.+)\k<x>/u; // Refers to an existing named capture group
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
