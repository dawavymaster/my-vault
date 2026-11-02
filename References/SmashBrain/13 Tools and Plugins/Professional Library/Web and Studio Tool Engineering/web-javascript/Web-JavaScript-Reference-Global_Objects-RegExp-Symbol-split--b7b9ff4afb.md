---
title: MDN — RegExp.prototype[Symbol.split]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.split
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33263cd08fdac6909cec2ac629ef1cd0400649004bcf064015e24b56542beb50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 574
---

# MDN — RegExp.prototype[Symbol.split]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.match()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) · [RegExp.prototypeSymbol.matchAll()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) · [RegExp.prototypeSymbol.search()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.split) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.split/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.split/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.RegExp.@@split`

## Reference text

The **`[Symbol.split]()`** method of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances specifies how [`String.prototype.split`](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) should behave when the regular expression is passed in as the separator.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype[Symbol.split](https://developer.mozilla.org/en-US/docs/W](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.split)

```js interactive-example
class RegExp1 extends RegExp {
  [Symbol.split](str, limit) {
    const result = RegExp.prototype[Symbol.split].call(this, str, limit);
    return result.map((x) => `(${x})`);
  }
}

console.log("2016-01-02".split(new RegExp1("-")));
// Expected output: Array ["(2016)", "(01)", "(02)"]

console.log("2016-01-02".split(/-/));
// Expected output: Array ["2016", "01", "02"]
```

## Syntax

```js-nolint
regexp[Symbol.split](str)
regexp[Symbol.split](str, limit)
```

### Parameters

- `str`
  - : The target of the split operation.
- `limit` *[optional]*
  - : Integer specifying a limit on the number of splits to be found. The `[Symbol.split]()` method still splits on every match of `this` RegExp pattern (or, in the Syntax above, `regexp`), until the number of split items match the `limit` or the string falls short of `this` pattern.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing substrings as its elements. Capturing groups are included.

## Description

This method exists for customizing the behavior of `split()` in `RegExp` subclasses. It is called internally in [String.prototype.split()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/split) when a `RegExp` is passed as the separator. For example, the following two examples return the same result.

```js
"a-b-c".split(/-/);

/-/[Symbol.split]("a-b-c");
```

Like [`[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md), `[Symbol.split]()` starts by using [`[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-species--56d407702f.md) to construct a new regex, thus avoiding mutating the original regexp in any way. The constructor receives `this` and the original flags, plus the `y` ("sticky") flag if it was not originally present. The `g` ("global") flag is irrelevant for the method's behavior. By default, due to the `RegExp()` constructor's behavior, [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) starts as 0.

If the target string is empty, and the regexp can match empty strings (for example, `/a?/`), an empty array is returned. Otherwise, if the regexp can't match an empty string, `[""]` is returned.

The regex's [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method is repeatedly called, advancing the `lastIndex` each time, until it is at the end of the string. If the current match is an empty string, or if the regexp doesn't match at the current position (since it's sticky), the `lastIndex` would still be advanced — if the regex is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), it would advance by one Unicode code point; otherwise, it advances by one UTF-16 code unit.

```js
console.log("😄".split(/(?:)/g)); // [ '\ud83d', '\ude04' ]
console.log("😄".split(/(?:)/gu)); // [ '😄' ]
```

For each match, the substring between the last matched string's end and the current matched string's beginning is first appended to the result array. Then, the capturing groups' values are appended one-by-one. The returned array's length will never exceed the `limit` parameter, if provided, while trying to be as close as possible. Therefore, the last match and its capturing groups may not all be present in the returned array if the array is already filled.

If there was no successful match anywhere in the string, the target string is returned as-is, wrapped in an array.

## Examples

### Direct call

This method can be used in almost the same way as
[String.prototype.split()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/split), except the different `this` and the
different order of arguments.

```js
const re = /-/g;
const str = "2016-01-02";
const result = re[Symbol.split](str);
console.log(result); // ["2016", "01", "02"]
```

### Using `[Symbol.split]()` in subclasses

Subclasses of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can override the `[Symbol.split]()` method to
modify the default behavior.

```js
class MyRegExp extends RegExp {
  [Symbol.split](str, limit) {
    const result = RegExp.prototype[Symbol.split].call(this, str, limit);
    return result.map((x) => `(${x})`);
  }
}

const re = new MyRegExp("-");
const str = "2016-01-02";
const result = str.split(re); // String.prototype.split calls re[Symbol.split]().
console.log(result); // ["(2016)", "(01)", "(02)"]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.split)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.split)

## See also

- [Polyfill of `RegExp.prototype[Symbol.split]` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [String.prototype.split()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/split)
- [`RegExp.prototype[Symbol.match]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md)
- [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)
- [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md)
- [`RegExp.prototype[Symbol.search]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)
- [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [RegExp.prototype.test()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/test)
- [Symbol.split](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/split)
