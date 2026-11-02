---
title: 'MDN — Backreference: \1, \2'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Backreference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5bafed2bdf26d9f04a0cf4214c686e544feb3febcb38e970e95eeaeb93cf18d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 481
---

# MDN — Backreference: \1, \2

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.ignoreCase](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [String.prototype.split()](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Backreference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/backreference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/backreference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.backreference`

## Reference text

A **backreference** refers to the submatch of a previous [capturing group](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) and matches the same text as that group. For [named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md), you may prefer to use the [named backreference](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md) syntax.

## Syntax

```regex
\N
```

> [!NOTE]
> `N` is not a literal character.

### Parameters

- `N`
  - : A positive integer referring to the number of a capturing group.

## Description

A backreference is a way to match the same text as previously matched by a capturing group. Capturing groups count from 1, so the first capturing group's result can be referenced with `\1`, the second with `\2`, and so on. `\0` is a [character escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) for the NUL character.

In [case-insensitive](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) matching, the backreference may match text with different casing from the original text.

```js
/(b)\1/i.test("bB"); // true
```

The backreference must refer to an existent capturing group. If the number it specifies is greater than the total number of capturing groups, a syntax error is thrown.

```js-nolint example-bad
/(a)\2/u; // SyntaxError: Invalid regular expression: Invalid escape
```

In [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), invalid backreferences become a [legacy octal escape](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) sequence. This is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

```js
/(a)\2/.test("a\x02"); // true
```

If the referenced capturing group is unmatched (for example, because it belongs to an unmatched alternative in a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)), or the group hasn't matched yet (for example, because it lies to the right of the backreference), the backreference always succeeds (as if it matches the empty string).

```js
/(?:a|(b))\1c/.test("ac"); // true
/\1(a)/.test("a"); // true
```

## Examples

### Pairing quotes

The following function matches the `title='xxx'` and `title="xxx"` patterns in a string. To ensure the quotes match, we use a backreference to refer to the first quote. Accessing the second capturing group (`[2]`) returns the string between the matching quote characters:

```js
function parseTitle(metastring) {
  return metastring.match(/title=(["'])(.*?)\1/)[2];
}

parseTitle('title="foo"'); // 'foo'
parseTitle("title='foo' lang='en'"); // 'foo'
parseTitle('title="Named capturing groups\' advantages"'); // "Named capturing groups' advantages"
```

### Matching duplicate words

The following function finds duplicate words in a string (which are usually typos). Note that it uses the `\w` [character class escape](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md), which only matches English letters but not any accented letters or other alphabets. If you want more generic matching, you may want to [split](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) the string by whitespace and iterate over the resulting array.

```js
function findDuplicates(text) {
  return text.match(/\b(\w+)\s+\1\b/i)?.[1];
}

findDuplicates("foo foo bar"); // 'foo'
findDuplicates("foo bar foo"); // undefined
findDuplicates("Hello hello"); // 'Hello'
findDuplicates("Hello hellos"); // undefined
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Backreference)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Backreference)

## See also

- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
