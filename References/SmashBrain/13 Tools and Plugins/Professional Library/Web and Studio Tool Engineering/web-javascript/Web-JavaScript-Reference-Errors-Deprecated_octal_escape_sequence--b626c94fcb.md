---
title: 'MDN — SyntaxError: octal escape sequences can''t be used in untagged template
  literals or in strict mode code'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Deprecated_octal_escape_sequence
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ce16a02d060f21f4a529c9371012efeac07525fa36407c71dda80439ab15f92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — SyntaxError: octal escape sequences can't be used in untagged template literals or in strict mode code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [String.raw()](Web-JavaScript-Reference-Global_Objects-String-raw--668ef7def6.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) · [Template literals (Template strings)](Web-JavaScript-Reference-Template_literals--6996f824dc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Deprecated_octal_escape_sequence) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/deprecated_octal_escape_sequence/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/deprecated_octal_escape_sequence/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "octal escape sequences can't be used in untagged template literals or in strict mode code" occurs when octal escape sequences are used in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) string literals or untagged template literals.

## Message

```plain
SyntaxError: Octal escape sequences are not allowed in strict mode. (V8-based)
SyntaxError: \8 and \9 are not allowed in strict mode. (V8-based)
SyntaxError: Octal escape sequences are not allowed in template strings. (V8-based)
SyntaxError: \8 and \9 are not allowed in template strings. (V8-based)
SyntaxError: octal escape sequences can't be used in untagged template literals or in strict mode code (Firefox)
SyntaxError: the escapes \8 and \9 can't be used in untagged template literals or in strict mode code (Firefox)
SyntaxError: The only valid numeric escape in strict mode is '\0' (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The [string escape sequence](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) of the form `\` followed by any number of digits, except a single `0`, is deprecated. If you want to represent a character by its code point value, you should use the `\x` or `\u` escape sequence instead, such as `\x01` or `\u0001` instead of `\1`.

[Untagged template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md) are never allowed to contain octal escape sequences, whether in strict mode or not. However, _tagged_ template literals can contain any form of escape sequence, and will cause the template array received by the tag function to contain `undefined`.

## Examples

### Octal escape sequences

```js-nolint example-bad
"use strict";

"\251";

// SyntaxError: octal escape sequences can't be used in untagged template literals or in strict mode code
```

### Valid octal numbers

For octal escape sequences, you can use hexadecimal escape sequences instead:

```js example-good
"\xA9";
```

If you want to represent some source text literally without interpreting any escape sequence, use [String.raw](Web-JavaScript-Reference-Global_Objects-String-raw--668ef7def6.md):

```js example-good
String.raw`\251`; // A string containing four characters
```

## See also

- [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
