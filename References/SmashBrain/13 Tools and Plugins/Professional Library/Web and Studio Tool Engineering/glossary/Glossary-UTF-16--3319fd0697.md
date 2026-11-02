---
title: MDN — UTF-16
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/UTF-16
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f19de08e75b9aad0dd33c1c3e55d0b59994b098970daee3e69785e165f69117
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 368
---

# MDN — UTF-16

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Unicode](Glossary-Unicode--e4587a52bc.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [String.prototype.charCodeAt()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-charCodeAt--0bd2a1171d.md) · [String.prototype.codePointAt()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-codePointAt--4443d2e3a1.md) · [String: length](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/UTF-16) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/utf-16/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/utf-16/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

UTF-16 is a [character encoding](https://developer.mozilla.org/en-US/docs/Glossary/character%20encoding) standard for [Unicode](Glossary-Unicode--e4587a52bc.md). It encodes each Unicode [code point](https://developer.mozilla.org/en-US/docs/Glossary/code%20point) using either one or two [code units](https://developer.mozilla.org/en-US/docs/Glossary/code%20unit). Each code unit is a 16-bit value.

Code points whose values are less than 2<sup>16</sup> are encoded as a single code unit that is numerically equal to the code point's value. These code points comprise the [Basic Multilingual Plane (BMP)](https://en.wikipedia.org/wiki/Plane_(Unicode)#Basic_Multilingual_Plane), and include the most common characters, including Latin, Greek, Cyrillic, and many East Asian characters.

For example, the Latin character "A" is assigned the code point `U+0041` in Unicode, and this is represented in UTF-16 as the single code unit `41`.

Code points whose values are greater than 2<sup>16</sup> are encoded using a pair of code units, which is called a _surrogate pair_. The values used for surrogate pairs are not used for Unicode code points, so as to avoid ambiguity.

For example, the emoji character "🦊" (Fox Face) is assigned the code point `U+1F98A` in Unicode, and this is represented in UTF-16 as the surrogate pair `d83e dd8a`.

## UTF-16 in JavaScript

Strings in JavaScript are represented using UTF-16, and many [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) APIs operate on code units, not code points. For example, [String.length](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md) returns `2` for a string containing a single Unicode character which is not in the BMP:

```js
const string = "🦊"; // U+1F98A
console.log(string.length); // 2
```

The [String.charCodeAt()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-charCodeAt--0bd2a1171d.md) method returns the code unit at the given index, and the [String.codePointAt()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-codePointAt--4443d2e3a1.md) method returns the code point at the given index:

```js
const string = "🦊"; // U+1F98A

console.log(string.charCodeAt(0).toString(16)); // d83e
console.log(string.charCodeAt(1).toString(16)); // dd8a

console.log(string.codePointAt(0).toString(16)); // 1f98a
```

See [UTF-16 characters, Unicode code points, and grapheme clusters](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) to learn more about working with UTF-16 strings in JavaScript.

## UTF-16 and UTF-8

[UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) is an alternative encoding for Unicode, which uses one to four bytes for each Unicode code point. UTF-8 is a much more common encoding for documents on the Web than UTF-16.

## UTF-16 and UCS-2

UCS-2 is an obsolete encoding for Unicode. It is the same as UTF-16, except it does not support surrogate pairs, so is not able to encode code points outside the BMP.

## See also

- [UTF-16 characters, Unicode code points, and grapheme clusters](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
- [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8)
- [UTF-16](https://en.wikipedia.org/wiki/UTF-16) on Wikipedia
