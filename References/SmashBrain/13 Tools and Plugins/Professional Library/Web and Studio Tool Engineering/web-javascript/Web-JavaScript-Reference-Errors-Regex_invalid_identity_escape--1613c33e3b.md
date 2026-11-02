---
title: 'MDN — SyntaxError: invalid identity escape in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_identity_escape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0ea95aff7e62608b39e958106fd241fe8305ded30cc7e312e0791ffc23055b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — SyntaxError: invalid identity escape in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character escape: \n, \u{...}](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) · [Literal character: a, b](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_identity_escape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_identity_escape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_identity_escape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid identity escape in regular expression" occurs when a [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) regular expression pattern contains an [escape sequence](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) that does not represent a recognized escape sequence.

## Message

```plain
SyntaxError: Invalid regular expression: /\q/u: Invalid escape (V8-based)
SyntaxError: invalid identity escape in regular expression (Firefox)
SyntaxError: Invalid regular expression: invalid escaped character for Unicode pattern (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

In Unicode-unaware mode, `\` could be used to escape any character, including those without a defined meaning. In these cases, the escaped character represents itself. For example, `\q` would match the character `q`. This severely limits the ability to add new escape sequences in the future, so in Unicode-aware mode, only recognized escape sequences are allowed. Do not add `\` redundantly.

This error is also thrown when the `\x` [character escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) is not followed by two hexadecimal digits.

For an exhaustive list of available escape sequences, see the [regular expressions reference](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md). For a table of which characters can appear literally escaped or unescaped in each context, see [literal characters](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md).

## Examples

### Invalid cases

```js example-bad
/[\f\v\n\t\ ]/u;
```

### Valid cases

```js example-good
// There's no need to escape the space
/[\f\v\n\t ]/u;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Escape sequences](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
- [Literal character: `a`, `b`](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md)
