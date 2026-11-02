---
title: 'MDN — Word boundary assertion: \b, \B'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Word_boundary_assertion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4490840d299586b474bd6e14505345d84dec7a34f8ab2f81bf89c7f00590cb55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — Word boundary assertion: \b, \B

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) · [Intl.Segmenter](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter--5e8a507756.md) · [RegExp.prototype.ignoreCase](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character class escape: \d, \D, \w, \W, \s, \S](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Word_boundary_assertion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/word_boundary_assertion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/word_boundary_assertion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.word_boundary_assertion`

## Reference text

A **word boundary assertion** checks if the current position in the string is a word boundary. A word boundary is where the next character is a word character and the previous character is not a word character, or vice versa.

## Syntax

```regex
\b
\B
```

## Description

`\b` asserts that the current position in the string is a word boundary. `\B` negates the assertion: it asserts that the current position is not a word boundary. Both are _assertions_, so unlike other [character escapes](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) or [character class escapes](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md), `\b` and `\B` don't consume any characters.

A word character includes the following:

- Letters (A–Z, a–z), numbers (0–9), and underscore (\_).
- If the regex is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) and the [`i`](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) flag is set, other Unicode characters that get canonicalized to one of the characters above through [case folding](https://unicode.org/Public/UCD/latest/ucd/CaseFolding.txt).

Word characters are also matched by the `\w` [character class escape](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md).

Out-of-bounds input positions are considered non-word characters. For example, the following are successful matches:

```js
/\ba/.exec("abc");
/c\b/.exec("abc");

/\B /.exec(" abc");
/ \B/.exec("abc ");
```

## Examples

### Detecting words

The following example detects if a string contains the word "thanks" or "thank you":

```js
function hasThanks(str) {
  return /\b(thanks|thank you)\b/i.test(str);
}

hasThanks("Thanks! You helped me a lot."); // true
hasThanks("Just want to say thank you for all your work."); // true
hasThanks("Thanksgiving is around the corner."); // false
```

> [!WARNING]
> Not all languages have clearly defined word boundaries. If you are working with languages like Chinese or Thai, where there are no whitespace separators, use a more advanced library like [Intl.Segmenter](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter--5e8a507756.md) to search for words instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Word_boundary_assertion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Word_boundary_assertion)

## See also

- [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Input boundary assertion: `^`, `$`](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md)
- [Lookahead assertion: `(?=...)`, `(?!...)`](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- [Lookbehind assertion: `(?<=...)`, `(?<!...)`](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
