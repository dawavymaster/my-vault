---
title: MDN — String.prototype.matchAll()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bffd7b6c7b749aee0500a9aa5ba104661ed7647293f7cb46eb90cab0803a7aed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 532
---

# MDN — String.prototype.matchAll()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototypeSymbol.matchAll()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/matchall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/matchall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.String.matchAll`

## Reference text

The **`matchAll()`** method of [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values returns an iterator of all results matching this string against a [regular expression](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md), including [capturing groups](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md).

[MDN InteractiveExample — JavaScript Demo: String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll)

```js interactive-example
const regexp = /t(e)(st(\d?))/g;
const str = "test1test2";

const array = [...str.matchAll(regexp)];

console.log(array[0]);
// Expected output: Array ["test1", "e", "st1", "1"]

console.log(array[1]);
// Expected output: Array ["test2", "e", "st2", "2"]
```

## Syntax

```js-nolint
matchAll(regexp)
```

### Parameters

- `regexp`
  - : A regular expression object, or any object that has a [`Symbol.matchAll`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/matchAll) method.

    If `regexp` is not a `RegExp` object and does not have a `Symbol.matchAll` method, it is implicitly converted to a [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) by using `new RegExp(regexp, 'g')`.

    If `regexp` [is a regex](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md), then it must have the global (`g`) flag set, or a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.

### Return value

An [iterable iterator object](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) (which is not restartable) of matches or an empty iterator if no matches are found. Each value yielded by the iterator is an array with the same shape as the return value of [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `regexp` [is a regex](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) that does not have the global (`g`) flag set (its [`flags`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/flags) property does not contain `"g"`).

## Description

The implementation of `String.prototype.matchAll` doesn't do much other than calling the `Symbol.matchAll` method of the argument with the string as the first parameter (apart from the extra input validation that the regex is global). The actual implementation comes from [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md).

## Examples

### Regexp.prototype.exec() and matchAll()

Without `matchAll()`, it's possible to use calls to [`regexp.exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) (and regexes with the `g` flag) in a loop to obtain all the matches:

```js
const regexp = /foo[a-z]*/g;
const str = "table football, foosball";
let match;

while ((match = regexp.exec(str)) !== null) {
  console.log(
    `Found ${match[0]} start=${match.index} end=${regexp.lastIndex}.`,
  );
}
// Found football start=6 end=14.
// Found foosball start=16 end=24.
```

With `matchAll()` available, you can avoid the [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) loop and `exec` with `g`. Instead, you get an iterator to use with the more convenient [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of), [array spreading](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), or [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) constructs:

```js
const regexp = /foo[a-z]*/g;
const str = "table football, foosball";
const matches = str.matchAll(regexp);

for (const match of matches) {
  console.log(
    `Found ${match[0]} start=${match.index} end=${
      match.index + match[0].length
    }.`,
  );
}
// Found football start=6 end=14.
// Found foosball start=16 end=24.

// matches iterator is exhausted after the for...of iteration
// Call matchAll again to create a new iterator
Array.from(str.matchAll(regexp), (m) => m[0]);
// [ "football", "foosball" ]
```

`matchAll` will throw an exception if the `g` flag is missing.

```js
const regexp = /[a-c]/;
const str = "abc";
str.matchAll(regexp);
// TypeError
```

`matchAll` internally makes a clone of the `regexp` — so, unlike [regexp.exec()](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md), `lastIndex` does not change as the string is scanned.

```js
const regexp = /[a-c]/g;
regexp.lastIndex = 1;
const str = "abc";
Array.from(str.matchAll(regexp), (m) => `${regexp.lastIndex} ${m[0]}`);
// [ "1 b", "1 c" ]
```

However, this means that unlike using [`regexp.exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) in a loop, you can't mutate `lastIndex` to make the regex advance or rewind.

### Better access to capturing groups (than String.prototype.match())

Another compelling reason for `matchAll` is the improved access to capture groups.

Capture groups are ignored when using [match()](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md) with the global `g` flag:

```js
const regexp = /t(e)(st(\d?))/g;
const str = "test1test2";

str.match(regexp); // ['test1', 'test2']
```

Using `matchAll`, you can access capture groups easily:

```js
const array = [...str.matchAll(regexp)];

array[0];
// ['test1', 'e', 'st1', '1', index: 0, input: 'test1test2', length: 4]
array[1];
// ['test2', 'e', 'st2', '2', index: 5, input: 'test1test2', length: 4]
```

### Using matchAll() with a non-RegExp implementing `[Symbol.matchAll]()`

If an object has a `Symbol.matchAll` method, it can be used as a custom matcher. The return value of `Symbol.matchAll` becomes the return value of `matchAll()`.

```js
const str = "Hmm, this is interesting.";

str.matchAll({
  [Symbol.matchAll](str) {
    return [["Yes, it's interesting."]];
  },
}); // returns [["Yes, it's interesting."]]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll)

## See also

- [Polyfill of `String.prototype.matchAll` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [es-shims polyfill of `String.prototype.matchAll`](https://www.npmjs.com/package/string.prototype.matchall)
- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) guide
- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match)
- [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)
- [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [RegExp.prototype.test()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/test)
- [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md)
