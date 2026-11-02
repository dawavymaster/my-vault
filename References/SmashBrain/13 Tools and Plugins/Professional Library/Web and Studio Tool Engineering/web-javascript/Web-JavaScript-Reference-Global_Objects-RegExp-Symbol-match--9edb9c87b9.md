---
title: MDN — RegExp.prototype[Symbol.match]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45c3f5e25778ba516a3f408809497bf5b4d045d61e3f36737fd34ebfd02525ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — RegExp.prototype[Symbol.match]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.matchAll()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) · [RegExp.prototypeSymbol.search()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md) · [RegExp.prototypeSymbol.split()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.RegExp.@@match`

## Reference text

The **`[Symbol.match]()`** method of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances specifies how [`String.prototype.match()`](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md) should behave. In addition, its presence (or absence) can influence whether an object is regarded as a regular expression.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype[Symbol.match](https://developer.mozilla.org/en-US/docs/W](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.match)

```js interactive-example
class RegExp1 extends RegExp {
  [Symbol.match](str) {
    const result = RegExp.prototype[Symbol.match].call(this, str);
    if (result) {
      return "VALID";
    }
    return "INVALID";
  }
}

console.log("2012-07-02".match(new RegExp1("(\\d+)-(\\d+)-(\\d+)")));
// Expected output: "VALID"
```

## Syntax

```js-nolint
regexp[Symbol.match](str)
```

### Parameters

- `str`
  - : A [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) that is a target of the match.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) whose contents depend on the presence or absence of the global (`g`) flag, or [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if no matches are found.

- If the `g` flag is used, all results matching the complete regular expression will be returned, but capturing groups are not included.
- If the `g` flag is not used, only the first complete match and its related capturing groups are returned. In this case, `match()` will return the same result as [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec) (an array with some extra properties).

## Description

This method exists for customizing match behavior within `RegExp` subclasses. It is called internally in [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match). For example, the following two examples return the same result.

```js
"abc".match(/a/);

/a/[Symbol.match]("abc");
```

If the regex is global (with the `g` flag), its [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) is first set to 0, so matching always starts from the beginning of the string, and the regex's [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method is repeatedly called until `exec()` returns `null`. If the current match is an empty string, the `lastIndex` would still be advanced — if the regex is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), it would advance by one Unicode code point; otherwise, it advances by one UTF-16 code unit.

```js
console.log("😄".match(/(?:)/g)); // [ '', '', '' ]
console.log("😄".match(/(?:)/gu)); // [ '', '' ]
```

If the regex is not global, `exec()` would only be called once and its result becomes the return value of `[Symbol.match]()`.

The `exec()` method automatically resets `lastIndex` to 0 when the last match fails, so for global regexes with `lastIndex` starting at 0, `[Symbol.match]()` generally produces no side-effects. However, when the regex is [sticky](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md) but not global, `exec()` is only called once and therefore does not reset `lastIndex` if the match was successful. In this case, each call to `match()` may return a different result.

```js
const re = /[abc]/y;
for (let i = 0; i < 5; i++) {
  console.log("abc".match(re), re.lastIndex);
}
// [ 'a' ] 1
// [ 'b' ] 2
// [ 'c' ] 3
// null 0
// [ 'a' ] 1
```

When the regex is sticky and global, it would still perform sticky matches — i.e., it would fail to match any occurrences beyond the `lastIndex`.

```js
console.log("ab-c".match(/[abc]/gy)); // [ 'a', 'b' ]
```

In addition, the `[Symbol.match]` property is used to check [whether an object is a regular expression](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md).

## Examples

### Direct call

This method can be used in _almost_ the same way as [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match), except the different `this` and the different arguments order.

```js
const re = /\d+/g;
const str = "2016-01-02";
const result = re[Symbol.match](str);
console.log(result); // ["2016", "01", "02"]
```

### Using `[Symbol.match]()` in subclasses

Subclasses of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can override the `[Symbol.match]()` method to modify the default behavior.

```js
class MyRegExp extends RegExp {
  [Symbol.match](str) {
    const result = RegExp.prototype[Symbol.match].call(this, str);
    if (!result) return null;
    return {
      group(n) {
        return result[n];
      },
    };
  }
}

const re = new MyRegExp("(\\d+)-(\\d+)-(\\d+)");
const str = "2016-01-02";
const result = str.match(re); // String.prototype.match calls re[Symbol.match]().
console.log(result.group(1)); // 2016
console.log(result.group(2)); // 01
console.log(result.group(3)); // 02
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.match)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.match)

## See also

- [Polyfill of `RegExp.prototype[Symbol.match]` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match)
- [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)
- [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)
- [`RegExp.prototype[Symbol.search]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)
- [`RegExp.prototype[Symbol.split]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)
- [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [RegExp.prototype.test()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/test)
- [Symbol.match](Web-JavaScript-Reference-Global_Objects-Symbol-match--b841ecc7d9.md)
