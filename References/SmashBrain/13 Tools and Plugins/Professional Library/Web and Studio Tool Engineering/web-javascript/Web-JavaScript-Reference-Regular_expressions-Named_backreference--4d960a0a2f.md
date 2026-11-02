---
title: 'MDN — Named backreference: \k<name>'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_backreference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 358cc0d8adf3efae18076de7c6ce7375b91710b62afc1cb3cb100e5f5cde226d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — Named backreference: \k<name>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_backreference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/named_backreference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/named_backreference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.named_backreference`

## Reference text

A **named backreference** refers to the submatch of a previous [named capturing group](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) and matches the same text as that group. For [unnamed capturing groups](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md), you need to use the normal [backreference](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) syntax.

## Syntax

```regex
\k<name>
```

### Parameters

- `name`
  - : The name of the group. Must be a valid [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) and refer to an existent named capturing group.

## Description

Named backreferences are very similar to normal backreferences: it refers to the text matched by a capturing group and matches the same text. The difference is that you refer to the capturing group by name instead of by number. This makes the regular expression more readable and easier to refactor and maintain.

In [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), the sequence `\k` only starts a named backreference if the regex contains at least one named capturing group. Otherwise, it is an [identity escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) and is the same as the literal character `k`. This is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

```js
/\k/.test("k"); // true
```

## Examples

### Pairing quotes

The following function matches the `title='xxx'` and `title="xxx"` patterns in a string. To ensure the quotes match, we use a backreference to refer to the first quote. Accessing the second capturing group (`[2]`) returns the string between the matching quote characters:

```js
function parseTitle(metastring) {
  return metastring.match(/title=(?<quote>["'])(.*?)\k<quote>/)[2];
}

parseTitle('title="foo"'); // 'foo'
parseTitle("title='foo' lang='en'"); // 'foo'
parseTitle('title="Named capturing groups\' advantages"'); // "Named capturing groups' advantages"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_backreference)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_backreference)

## See also

- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Backreference: `\1`, `\2`](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)
