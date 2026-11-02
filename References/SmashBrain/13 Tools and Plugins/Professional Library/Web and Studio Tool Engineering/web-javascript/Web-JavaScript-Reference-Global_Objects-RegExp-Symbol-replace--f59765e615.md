---
title: MDN — RegExp.prototype[Symbol.replace]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.replace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5723edc57488489e11f076522fa324dd1eca342cfa4f8367c376acf293a3185d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 590
---

# MDN — RegExp.prototype[Symbol.replace]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.match()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md) · [RegExp.prototypeSymbol.matchAll()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md) · [RegExp.prototypeSymbol.search()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md) · [RegExp.prototypeSymbol.split()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md) · [RegExp.prototype.exec()](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.replace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.replace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/symbol.replace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.RegExp.@@replace`

## Reference text

The **`[Symbol.replace]()`** method of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) instances specifies how [`String.prototype.replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md) and [`String.prototype.replaceAll()`](Web-JavaScript-Reference-Global_Objects-String-replaceAll--b3acfff7a6.md) should behave when the regular expression is passed in as the pattern.

[MDN InteractiveExample — JavaScript Demo: RegExp.prototype[Symbol.replace](https://developer.mozilla.org/en-US/docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.replace)

<!-- cSpell:ignore tball -->

```js interactive-example
class RegExp1 extends RegExp {
  [Symbol.replace](str) {
    return RegExp.prototype[Symbol.replace].call(this, str, "#!@?");
  }
}

console.log("football".replace(new RegExp1("foo")));
// Expected output: "#!@?tball"
```

## Syntax

```js-nolint
regexp[Symbol.replace](str, replacement)
```

### Parameters

- `str`
  - : A [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) that is a target of the replacement.
- `replacement`
  - : Can be a string or a function.
    - If it's a string, it will replace the substring matched by the current regexp. A number of special replacement patterns are supported; see the [Specifying a string as the replacement](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md) section of `String.prototype.replace`.
    - If it's a function, it will be invoked for every match and the return value is used as the replacement text. The arguments supplied to this function are described in the [Specifying a function as the replacement](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md) section of `String.prototype.replace`.

### Return value

A new string, with one, some, or all matches of the pattern replaced by the specified replacement.

## Description

This method exists for customizing replace behavior in `RegExp` subclasses. It is called internally in [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace) and [String.prototype.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replaceAll) if the `pattern` argument is a [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) object. For example, the following two examples return the same result.

```js
"abc".replace(/a/, "A");

/a/[Symbol.replace]("abc", "A");
```

If the regex is global (with the `g` flag), its [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) is first set to 0, so matching always starts from the beginning of the string, and the regex's [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) method is repeatedly called until `exec()` returns `null`. If the current match is an empty string, the `lastIndex` would still be advanced — if the regex is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), it would advance by one Unicode code point; otherwise, it advances by one UTF-16 code unit.

```js
console.log("😄".replace(/(?:)/g, " ")); // " \ud83d \ude04 "
console.log("😄".replace(/(?:)/gu, " ")); // " 😄 "
```

If the regex is not global, `exec()` would only be called once.

Substitution happens after all matching substrings are identified. For each successful `exec()` result, a substitution string is created based on the `replacement` argument, the process of which is described in [`String.prototype.replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md).

The `exec()` method automatically resets `lastIndex` to 0 when the last match fails, so for global regexes with `lastIndex` starting at 0, `[Symbol.replace]()` generally produces no side-effects. However, when the regex is [sticky](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md) but not global, `exec()` is only called once and therefore does not reset `lastIndex` if the match was successful. In this case, each call to `replace()` may return a different result.

```js
const re = /a/y;

for (let i = 0; i < 5; i++) {
  console.log("aaa".replace(re, "b"), re.lastIndex);
}

// baa 1
// aba 2
// aab 3
// aaa 0
// baa 1
```

When the regex is sticky and global, it would still perform sticky matches — i.e., it would fail to match any occurrences beyond the `lastIndex`.

```js
console.log("aa-a".replace(/a/gy, "b")); // "bb-a"
```

## Examples

### Direct call

This method can be used in almost the same way as [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace), except the different `this` and the different arguments order.

```js
const re = /-/g;
const str = "2016-01-01";
const newStr = re[Symbol.replace](str, ".");
console.log(newStr); // 2016.01.01
```

### Using `[Symbol.replace]()` in subclasses

Subclasses of [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can override the `[Symbol.replace]()` method to modify the default behavior.

```js
class MyRegExp extends RegExp {
  constructor(pattern, flags, count) {
    super(pattern, flags);
    this.count = count;
  }
  [Symbol.replace](str, replacement) {
    // Perform [Symbol.replace]() `count` times.
    let result = str;
    for (let i = 0; i < this.count; i++) {
      result = RegExp.prototype[Symbol.replace].call(this, result, replacement);
    }
    return result;
  }
}

const re = new MyRegExp("\\d", "", 3);
const str = "01234567";
const newStr = str.replace(re, "#"); // String.prototype.replace calls re[Symbol.replace]().
console.log(newStr); // ###34567
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.replace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/Symbol.replace)

## See also

- [Polyfill of `RegExp.prototype[Symbol.replace]` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace)
- [String.prototype.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replaceAll)
- [`RegExp.prototype[Symbol.match]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-match--9edb9c87b9.md)
- [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)
- [`RegExp.prototype[Symbol.search]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-search--4565418a58.md)
- [`RegExp.prototype[Symbol.split]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-split--b7b9ff4afb.md)
- [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [RegExp.prototype.test()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/test)
- [Symbol.replace](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/replace)
