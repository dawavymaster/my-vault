---
title: 'MDN — SyntaxError: invalid unicode escape in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_unicode_escape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55e86b91c62e55b786c391b0a7cf377860d929a2ddc4351539784608c106f466
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — SyntaxError: invalid unicode escape in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character escape: \n, \u{...}](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_unicode_escape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_unicode_escape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_unicode_escape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid unicode escape in regular expression" occurs when the `\c` and `\u` [character escapes](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) are not followed by valid characters.

## Message

```plain
SyntaxError: Invalid regular expression: /\u{123456}/u: Invalid Unicode escape (V8-based)
SyntaxError: invalid unicode escape in regular expression (Firefox)
SyntaxError: Invalid regular expression: invalid Unicode code point \u{} escape (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

In [Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), the `\c` [escape sequence](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) must be followed by a letter from `A` to `Z` or `a` to `z`, and the `\u` escape sequence must either be followed by 4 hexadecimal digits, or 1 to 6 hexadecimal digits enclosed in curly braces (`{}`). Furthermore, when using the `\u{xxx}` escape sequence, the digits must represent a valid Unicode code point, which means its value cannot exceed `10FFFF`.

## Examples

### Invalid cases

```js example-bad
/\u{123456}/u; // Unicode code point is too large
/\u65/u; // Not enough digits
/\c1/u; // Not a letter
```

### Valid cases

```js example-good
/\u0065/u; // Lowercase "e"
/\u{1f600}/u; // Grinning face emoji
/\cA/u; // U+0001 (Start of Heading)
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
