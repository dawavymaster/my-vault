---
title: MDN — RegExp.prototype.global
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/global
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 19c4f85fe1dafc4907d7571d84565b65538af532a6c5e29c7554018e01edd76f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — RegExp.prototype.global

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.match()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) · [RegExp.prototype.exec()](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) · [RegExp: lastIndex](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) · [String.prototype.match()](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/global) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/global/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/global/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.RegExp.global`

## Reference text

The **`global`** accessor property of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances returns whether or not the `g` flag is used with this regular expression.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype.global](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/global)

```js interactive-example
const regex1 = /foo/g;

console.log(regex1.global);
// Expected output: true

const regex2 = /bar/i;

console.log(regex2.global);
// Expected output: false
```

## Description

`RegExp.prototype.global` has the value `true` if the `g` flag was used; otherwise, `false`. The `g` flag indicates that the regular expression should be tested against all possible matches in a string. Each call to [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) will update its [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) property, so that the next call to `exec()` will start at the next character.

Some methods, such as [`String.prototype.matchAll()`](Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md) and [`String.prototype.replaceAll()`](Web-JavaScript-Reference-Global_Objects-String-replaceAll--b3acfff7a6.md), will validate that, if the parameter is a regex, it is global. The regex's [`[Symbol.match]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) and [`[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) methods (called by [`String.prototype.match()`](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md) and [`String.prototype.replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md)) would also have different behaviors when the regex is global.

The set accessor of `global` is `undefined`. You cannot change this property directly.

## Examples

### Using global

```js
const globalRegex = /foo/g;

const str = "fooexamplefoo";
console.log(str.replace(globalRegex, "")); // example

const nonGlobalRegex = /foo/;
console.log(str.replace(nonGlobalRegex, "")); // examplefoo
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/global)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/global)

## See also

- [RegExp.prototype.lastIndex](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/lastIndex)
- [RegExp.prototype.dotAll](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/dotAll)
- [RegExp.prototype.hasIndices](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/hasIndices)
- [RegExp.prototype.ignoreCase](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/ignoreCase)
- [RegExp.prototype.multiline](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/multiline)
- [RegExp.prototype.source](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/source)
- [RegExp.prototype.sticky](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/sticky)
- [RegExp.prototype.unicode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/unicode)
