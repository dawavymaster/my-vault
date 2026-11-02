---
title: 'MDN — SyntaxError: invalid regexp group'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f62af79019fbcf9e264cc33ffa2096245e3c368aa81d95ca49ff84f08f064d23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — SyntaxError: invalid regexp group

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Capturing group: (...)](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) · [Lookahead assertion: (?=...), (?!...)](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) · [Lookbehind assertion: (?<=...), (?<!...)](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md) · [Modifier: (?ims-ims:...)](Web-JavaScript-Reference-Regular_expressions-Modifier--56514cb426.md) · [Named capturing group: (?<name>...)](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid regexp group" occurs when the sequence `(?` does not start a valid group syntax. Recognized group syntaxes that start with `(?` include:

- `(?:` for [non-capturing groups](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
- `(?=` for [positive lookahead](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- `(?!` for negative lookahead
- `(?<=` for [positive lookbehind](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
- `(?<!` for negative lookbehind
- `(?<` for [named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- `(?-i:`, `(?i:`, `(?m:`, `(?ims-:`, etc. for [modifiers](Web-JavaScript-Reference-Regular_expressions-Modifier--56514cb426.md)

`(?` followed by any other character would cause this error.

## Message

```plain
SyntaxError: Invalid regular expression: /(?1)/: Invalid group (V8-based)
SyntaxError: invalid regexp group (Firefox)
SyntaxError: Invalid regular expression: unrecognized character after (? (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

`?` is not an [atom](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md), so it does not make sense to appear at the start of a [capturing group](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) (`?` is a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) and should be placed after an atom). Maybe you want to match the `?` character literally, in which case you should escape it with a backslash (`\?`). Maybe you remembered the regex syntax wrong, and you intend to use one of the recognized group syntaxes listed above. Maybe you are using a feature that is not supported by the current JavaScript engine.

## Examples

### Invalid cases

```js example-bad
/Hello(?|!)/;
// This is Perl syntax
/(?[\p{Thai}&\p{Digit}])/;
```

### Valid cases

```js example-good
/Hello(\?|!)/;
// This is JavaScript syntax for character set operations
/[\p{Script=Thai}&&\p{Nd}]/v;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Lookahead assertion: `(?=...)`, `(?!...)`](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- [Lookbehind assertion: `(?<=...)`, `(?<!...)`](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
- [Modifier: `(?ims-ims:...)`](Web-JavaScript-Reference-Regular_expressions-Modifier--56514cb426.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
