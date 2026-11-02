---
title: MDN — RegExp.prototype[Symbol.matchAll]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.matchAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a48f14217119dbb841aa4d1f0749609f998992fc4e8c726c138cc997941331d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 478
---

# MDN — RegExp.prototype[Symbol.matchAll]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.match()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.matchAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.matchall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.matchall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.RegExp.@@matchAll`

## Reference text

The **`[Symbol.matchAll]()`** method of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances specifies how [`String.prototype.matchAll`](Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md) should behave.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype[Symbol.matchAll](https://developer.mozilla.org/en-US/doc](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.matchAll)

```js interactive-example
class MyRegExp extends RegExp {
  [Symbol.matchAll](str) {
    const result = RegExp.prototype[Symbol.matchAll].call(this, str);
    if (!result) {
      return null;
    }
    return Array.from(result);
  }
}

const re = new MyRegExp("-\\d+", "g");
console.log("2016-01-02|2019-03-07".matchAll(re));
// Expected output: Array [Array ["-01"], Array ["-02"], Array ["-03"], Array ["-07"]]
```

## Syntax

```js-nolint
regexp[Symbol.matchAll](str)
```

### Parameters

- `str`
  - : A [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) that is a target of the match.

### Return value

An [iterable iterator object](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) (which is not restartable) of matches. Each match is an array with the same shape as the return value of [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec).

## Description

This method exists for customizing the behavior of `matchAll()` in [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) subclasses. It is called internally in [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll). For example, the following two examples return the same result.

```js
"abc".matchAll(/a/g);

/a/g[Symbol.matchAll]("abc");
```

Like [`[Symbol.split]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md), `[Symbol.matchAll]()` starts by using [`[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-species--56d407702f.md) to construct a new regex, thus avoiding mutating the original regexp in any way. The constructor receives `this` and the original flags. [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) starts as the original regex's value.

```js
const regexp = /[a-c]/g;
regexp.lastIndex = 1;
const str = "abc";
Array.from(str.matchAll(regexp), (m) => `${regexp.lastIndex} ${m[0]}`);
// [ "1 b", "1 c" ]
```

If the regex is global (with the `g` flag), each time the returned iterator's `next()` method is called, the regex's [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) is called and the result is yielded. If the current match is an empty string, the [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) will still be advanced. If the regex has the [`u`](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) flag, it advances by one Unicode code point; otherwise, it advances by one UTF-16 code point.

```js
console.log(Array.from("😄".matchAll(/(?:)/g)));
// [ [ "" ], [ "" ], [ "" ] ]

console.log(Array.from("😄".matchAll(/(?:)/gu)));
// [ [ "" ], [ "" ] ]
```

If the regex is not global, the returned iterator yields the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) result once and then completes. (The validation that the input is a global regex happens in [`String.prototype.matchAll()`](Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md). `[Symbol.matchAll]()` does not validate the flags of `this`.)

When the regex is sticky and global, it will still perform sticky matches — i.e., it will not match any occurrences beyond the `lastIndex`.

```js
console.log(Array.from("ab-c".matchAll(/[abc]/gy)));
// [ [ "a" ], [ "b" ] ]
```

## Examples

### Direct call

This method can be used in almost the same way as [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll), except for the different value of `this` and the different order of arguments.

```js
const re = /\d+/g;
const str = "2016-01-02";
const result = re[Symbol.matchAll](str);

console.log(Array.from(result, (x) => x[0]));
// [ "2016", "01", "02" ]
```

### Using `[Symbol.matchAll]()` in subclasses

Subclasses of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can override the `[Symbol.matchAll]()` method to modify the default behavior.

For example, to return an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instead of an [iterator](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md):

```js
class MyRegExp extends RegExp {
  [Symbol.matchAll](str) {
    const result = RegExp.prototype[Symbol.matchAll].call(this, str);
    return result ? Array.from(result) : null;
  }
}

const re = new MyRegExp("(\\d+)-(\\d+)-(\\d+)", "g");
const str = "2016-01-02|2019-03-07";
const result = str.matchAll(re);

console.log(result[0]);
// [ "2016-01-02", "2016", "01", "02" ]

console.log(result[1]);
// [ "2019-03-07", "2019", "03", "07" ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.matchAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.matchAll)

## See also

- [Polyfill of `RegExp.prototype[Symbol.matchAll]` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [es-shims polyfill of `RegExp.prototype[Symbol.matchAll]`](https://www.npmjs.com/package/string.prototype.matchall)
- [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll)
- [`RegExp.prototype[Symbol.match]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md)
- [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)
- [`RegExp.prototype[Symbol.search]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)
- [`RegExp.prototype[Symbol.split]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)
- [Symbol.matchAll](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/matchAll)
