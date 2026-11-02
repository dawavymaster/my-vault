---
title: 'MDN — SyntaxError: raw bracket is not allowed in regular expression with unicode
  flag'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_raw_bracket
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e80349433e6963d176c0498439e76fd31f832709ef6fb4d6c7c408d57a0aad3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — SyntaxError: raw bracket is not allowed in regular expression with unicode flag

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SyntaxError: incomplete quantifier in regular expression](Web-JavaScript-Reference-Errors-Regex_incomplete_quantifier--c304093ca6.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character class: ..., ^...](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) · [Character escape: \n, \u{...}](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) · [Quantifier: *, +, ?, {n}, {n,}, {n,m}](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_raw_bracket) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_raw_bracket/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_raw_bracket/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "raw bracket is not allowed in regular expression with unicode flag" occurs when a [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) regular expression pattern contains a raw bracket (`{`, `}`, `]`) that is not part of a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) or [character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md).

## Message

```plain
SyntaxError: Invalid regular expression: /{/u: Lone quantifier brackets (V8-based)
SyntaxError: raw bracket is not allowed in regular expression with unicode flag (Firefox)
SyntaxError: Invalid regular expression: incomplete {} quantifier for Unicode pattern (Safari)
SyntaxError: Invalid regular expression: unmatched ] or } bracket for Unicode pattern (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

In Unicode-unaware mode, `{`, `}`, and `]` that are not part of a quantifier or character class are treated as literal characters. This may hide errors in your code and is therefore deprecated and disallowed in Unicode-aware mode. You should either check whether you have invalid syntax or you should [escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) the characters to match them literally.

If `{` appears in a context that accepts a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md), it is treated as the start of a quantifier. If what follows it is not a valid quantifier, another syntax error, [incomplete quantifier](Web-JavaScript-Reference-Errors-Regex_incomplete_quantifier--c304093ca6.md), is thrown.

## Examples

### Invalid cases

```js example-bad
/\{{MDN_Macro}}/u;
/\[sic]/u;
```

### Valid cases

<!-- Note: the {} need to be double-escaped, once for Yari -->

```js example-good
// All { and } need to be escaped
/\\{\\{MDN_Macro\\}\\}/u;
// The ] needs to be escaped
/\[sic\]/u;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
- [Quantifier: `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}`](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)
