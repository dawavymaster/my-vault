---
title: MDN — String.prototype.toWellFormed()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toWellFormed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7a2444c7d1bdbccdfe4a3c9e3253738beb69cb46f93bc12471bfb4160a7052a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — String.prototype.toWellFormed()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [String.prototype.isWellFormed()](Web-JavaScript-Reference-Global_Objects-String-isWellFormed--1c48fd3a46.md) · [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toWellFormed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/towellformed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/towellformed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.String.toWellFormed`

## Reference text

The **`toWellFormed()`** method of [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values returns a string where all [lone surrogates](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) of this string are replaced with the Unicode replacement character U+FFFD.

## Syntax

```js-nolint
toWellFormed()
```

### Parameters

None.

### Return value

A new string that is a copy of this string, with all lone surrogates replaced with the Unicode replacement character U+FFFD. If `str` [is well formed](Web-JavaScript-Reference-Global_Objects-String-isWellFormed--1c48fd3a46.md), a new string is still returned (essentially a copy of `str`).

## Description

Strings in JavaScript are UTF-16 encoded. UTF-16 encoding has the concept of _surrogate pairs_, which is introduced in detail in the [UTF-16 characters, Unicode code points, and grapheme clusters](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) section.

`toWellFormed()` iterates through the code units of this string, and replaces any lone surrogates with the [Unicode replacement character](https://en.wikipedia.org/wiki/Specials_(Unicode_block)#Replacement_character) U+FFFD `�`. This ensures that the returned string is well-formed and can be used in functions that expect well-formed strings, such as [encodeURI](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md). Compared to a custom implementation, `toWellFormed()` is more efficient, as engines can directly access the internal representation of strings.

When ill-formed strings are used in certain contexts, such as [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder), they are automatically converted to well-formed strings using the same replacement character. When lone surrogates are rendered, they are also rendered as the replacement character (a diamond with a question mark inside).

## Examples

### Using toWellFormed()

```js
const strings = [
  // Lone leading surrogate
  "ab\uD800",
  "ab\uD800c",
  // Lone trailing surrogate
  "\uDFFFab",
  "c\uDFFFab",
  // Well-formed
  "abc",
  "ab\uD83D\uDE04c",
];

for (const str of strings) {
  console.log(str.toWellFormed());
}
// Logs:
// "ab�"
// "ab�c"
// "�ab"
// "c�ab"
// "abc"
// "ab😄c"
```

### Avoiding errors in encodeURI()

[encodeURI](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md) throws an error if the string passed is not well-formed. This can be avoided by using `toWellFormed()` to convert the string to a well-formed string first.

```js
const illFormed = "https://example.com/search?q=\uD800";

try {
  encodeURI(illFormed);
} catch (e) {
  console.log(e); // URIError: URI malformed
}

console.log(encodeURI(illFormed.toWellFormed())); // "https://example.com/search?q=%EF%BF%BD"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toWellFormed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toWellFormed)

## See also

- [Polyfill of `String.prototype.toWellFormed` in `core-js`](https://github.com/zloirock/core-js#well-formed-unicode-strings)
- [es-shims polyfill of `String.prototype.toWellFormed`](https://www.npmjs.com/package/string.prototype.towellformed)
- [String.prototype.isWellFormed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/isWellFormed)
- [String.prototype.normalize()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/normalize)
