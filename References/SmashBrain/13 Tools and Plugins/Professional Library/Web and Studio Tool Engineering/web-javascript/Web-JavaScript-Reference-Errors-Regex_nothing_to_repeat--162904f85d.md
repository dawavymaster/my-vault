---
title: 'MDN — SyntaxError: nothing to repeat'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_nothing_to_repeat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 443707f9ed210c143a86d8449a6288e0c4564b0308ab2ff8d58f1d9b82d3087f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — SyntaxError: nothing to repeat

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Capturing group: (...)](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) · [Disjunction: |](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) · [Lookahead assertion: (?=...), (?!...)](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) · [Quantifier: *, +, ?, {n}, {n,}, {n,m}](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_nothing_to_repeat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_nothing_to_repeat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_nothing_to_repeat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "nothing to repeat" or "invalid quantifier in regular expression" occurs when a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) in a regular expression is applied to nothing or applied to an [assertion](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md).

## Message

```plain
SyntaxError: Invalid regular expression: /\b+/: Nothing to repeat (V8-based)
SyntaxError: Invalid regular expression: /(?=)+/u: Invalid quantifier (V8-based)
SyntaxError: nothing to repeat (Firefox)
SyntaxError: invalid quantifier in regular expression (Firefox)
SyntaxError: Invalid regular expression: nothing to repeat (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

[Quantifiers](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) are used to specify how many times a character or group of characters can appear in a regular expression. For example, `a{3}` matches the character `a` exactly three times. Therefore, if the thing preceding the quantifier is not something that matches characters, the quantifier is invalid. For example: quantifiers at the start of a [capturing group](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md), at the start of a [disjunction alternative](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md), etc., cannot repeat anything. [Assertions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) don't consume characters, so it also doesn't make sense to repeat them.

In [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), there's a deprecated syntax that allows the [lookahead assertions](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) to be quantified. This is a deprecated syntax and you should not rely on it.

## Examples

### Invalid cases

```js example-bad
/\b+/; // \b is a word boundary assertion, it doesn't consume characters
/(*hello*)/;
```

### Valid cases

```js example-good
/b+/; // b is a character, it can be repeated
/(\*hello\*)/; // Escape the asterisks to match them literally
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Quantifier: `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}`](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)
