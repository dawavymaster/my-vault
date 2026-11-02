---
title: 'MDN — SyntaxError: \ at end of pattern'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_backslash_at_end_of_pattern
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7af4fba0eca09a42941971952d24c02f9b55aab56ec10b873999de4acc5e080a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — SyntaxError: \ at end of pattern

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp() constructor](Web-JavaScript-Reference-Global_Objects-RegExp-RegExp--992f0bdf64.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character escape: \n, \u{...}](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_backslash_at_end_of_pattern) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_backslash_at_end_of_pattern/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_backslash_at_end_of_pattern/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "\ at end of pattern" occurs when a regular expression pattern ends with an unescaped backslash (`\`). In a regex literal, the backslash would cause the closing slash `/` to be a literal character, so this can only appear when using the [RegExp()](Web-JavaScript-Reference-Global_Objects-RegExp-RegExp--992f0bdf64.md) constructor.

## Message

```plain
SyntaxError: Invalid regular expression: /\/: \ at end of pattern (V8-based)
SyntaxError: \ at end of pattern (Firefox)
SyntaxError: Invalid regular expression: \ at end of pattern (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

A backslash cannot appear literally in a regular expression. It either precedes another character to [escape it](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md), or is itself escaped by another backslash. A backslash at the end of a regular expression pattern is invalid because it is not escaping anything.

## Examples

### Double-escaping backslashes

This error can only happen when using the `RegExp()` constructor. Consider the following code, which intends to match a single backslash character:

```js example-bad
const pattern = new RegExp("\\");
```

In JavaScript strings, backslashes are also escape sequences. Therefore, the two backslashes in the string literal `"\\"` are interpreted as a single backslash. The `RegExp()` constructor then only sees a single backslash character in the regex source. To fix this, you need to double-escape the backslash:

```js example-good
const pattern = new RegExp("\\\\");
```

The four backslashes in the string literal represent two backslashes in the regex source, which then becomes a [character escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) for a single backslash literal character.

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Escape sequences](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
