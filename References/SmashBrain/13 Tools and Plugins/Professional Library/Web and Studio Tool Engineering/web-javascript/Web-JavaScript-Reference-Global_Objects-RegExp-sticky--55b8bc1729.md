---
title: MDN — RegExp.prototype.sticky
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/sticky
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cba8a8776d53aab9f82445f2045bae608cb41894bf5d17525e8ebb882383dd1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 820
---

# MDN — RegExp.prototype.sticky

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.match()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) · [RegExp.prototypeSymbol.matchAll()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) · [RegExp.prototypeSymbol.search()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md) · [RegExp.prototypeSymbol.split()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/sticky) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/sticky/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/sticky/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.RegExp.sticky`

## Reference text

The **`sticky`** accessor property of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances returns whether or not the `y` flag is used with this regular expression.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype.sticky](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/sticky)

```js interactive-example
const str = "table football";
const regex = /foo/y;

regex.lastIndex = 6;

console.log(regex.sticky);
// Expected output: true

console.log(regex.test(str));
// Expected output: true

console.log(regex.test(str));
// Expected output: false
```

## Description

`RegExp.prototype.sticky` has the value `true` if the `y` flag was used; otherwise, `false`. The `y` flag indicates that the regex attempts to match the target string only from the index indicated by the [lastIndex](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) property (and unlike a global regex, does not attempt to match from any later indexes).

The set accessor of `sticky` is `undefined`. You cannot change this property directly.

For both sticky regexes and [global](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md) regexes:

- They start matching at `lastIndex`.
- When the match succeeds, `lastIndex` is advanced to the end of the match.
- When `lastIndex` is out of bounds of the currently matched string, `lastIndex` is reset to 0.

However, for the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method, the behavior when matching fails is different:

- When the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method is called on a sticky regex, if the regex fails to match at `lastIndex`, the regex immediately returns `null` and resets `lastIndex` to 0.
- When the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method is called on a global regex, if the regex fails to match at `lastIndex`, it tries to match from the next character, and so on until a match is found or the end of the string is reached.

For the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method, a regex that's both sticky and global behaves the same as a sticky and non-global regex. Because [`test()`](Web-JavaScript-Reference-Global_Objects-RegExp-test--2dd7c4d421.md) is a simple wrapper around `exec()`, `test()` would ignore the global flag and perform sticky matches as well. However, due to many other methods special-casing the behavior of global regexes, the global flag is, in general, orthogonal to the sticky flag.

- [`String.prototype.matchAll()`](Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md) (which calls [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)): `y`, `g` and `gy` are all different.
  - For `y` regexes: `matchAll()` throws; `[Symbol.matchAll]()` yields the `exec()` result exactly once, without updating the regex's `lastIndex`.
  - For `g` or `gy` regexes: returns an iterator that yields a sequence of `exec()` results.
- [`String.prototype.match()`](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md) (which calls [`RegExp.prototype[Symbol.match]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md)): `y`, `g` and `gy` are all different.
  - For `y` regexes: returns the `exec()` result and updates the regex's `lastIndex`.
  - For `g` or `gy` regexes: returns an array of all `exec()` results.
- [`String.prototype.search()`](Web-JavaScript-Reference-Global_Objects-String-search--f97f3f40ba.md) (which calls [`RegExp.prototype[Symbol.search]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)): the `g` flag is always irrelevant.
  - For `y` or `gy` regexes: always returns `0` (if the very beginning of the string matches) or `-1` (if the beginning doesn't match), without updating the regex's `lastIndex` when it exits.
  - For `g` regexes: returns the index of the first match in the string, or `-1` if no match is found.
- [`String.prototype.split()`](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) (which calls [`RegExp.prototype[Symbol.split]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)): `y`, `g`, and `gy` all have the same behavior.
- [`String.prototype.replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md) (which calls [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)): `y`, `g` and `gy` are all different.
  - For `y` regexes: replaces once at the current `lastIndex` and updates `lastIndex`.
  - For `g` and `gy` regexes: replaces all occurrences matched by `exec()`.
- [`String.prototype.replaceAll()`](Web-JavaScript-Reference-Global_Objects-String-replaceAll--b3acfff7a6.md) (which calls [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)): `y`, `g` and `gy` are all different.
  - For `y` regexes: `replaceAll()` throws.
  - For `g` and `gy` regexes: replaces all occurrences matched by `exec()`.

## Examples

### Using a regular expression with the sticky flag

```js
const str = "#foo#";
const regex = /foo/y;

regex.lastIndex = 1;
regex.test(str); // true
regex.lastIndex = 5;
regex.test(str); // false (lastIndex is taken into account with sticky flag)
regex.lastIndex; // 0 (reset after match failure)
```

### Anchored sticky flag

For several versions, Firefox's SpiderMonkey engine had [a bug](https://bugzil.la/773687) with regard to the `^` assertion and the sticky flag which allowed expressions starting with the `^` assertion and using the sticky flag to match when they shouldn't. The bug was introduced some time after Firefox 3.6 (which had the sticky flag but not the bug) and fixed in 2015. Perhaps because of the bug, the specification [specifically calls out](https://tc39.es/ecma262/multipage/text-processing.html#sec-compileassertion) the fact that:

> Even when the `y` flag is used with a pattern, `^` always matches only at the beginning of _Input_, or (if _rer_.[[Multiline]] is `true`) at the beginning of a line.

Examples of correct behavior:

```js
const regex1 = /^foo/y;
regex1.lastIndex = 2;
regex1.test("..foo"); // false - index 2 is not the beginning of the string

const regex2 = /^foo/my;
regex2.lastIndex = 2;
regex2.test("..foo"); // false - index 2 is not the beginning of the string or line
regex2.lastIndex = 2;
regex2.test(".\nfoo"); // true - index 2 is the beginning of a line
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/sticky)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/sticky)

## See also

- [Polyfill of the `sticky` flag in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [RegExp.prototype.lastIndex](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/lastIndex)
- [RegExp.prototype.dotAll](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/dotAll)
- [RegExp.prototype.global](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/global)
- [RegExp.prototype.hasIndices](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/hasIndices)
- [RegExp.prototype.ignoreCase](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/ignoreCase)
- [RegExp.prototype.multiline](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/multiline)
- [RegExp.prototype.source](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/source)
- [RegExp.prototype.unicode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/unicode)
