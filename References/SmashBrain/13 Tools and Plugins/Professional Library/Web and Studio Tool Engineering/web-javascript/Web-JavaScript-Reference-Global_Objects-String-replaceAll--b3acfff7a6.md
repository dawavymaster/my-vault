---
title: MDN — String.prototype.replaceAll()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53f5e3a6719b39a8e0138d89e32b52b31b07a770d2b8de6a364377628ca93fa9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 558
---

# MDN — String.prototype.replaceAll()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp() constructor](Web-JavaScript-Reference-Global_Objects-RegExp-RegExp--992f0bdf64.md) · [RegExp.prototypeSymbol.replace()](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md) · [RegExp.escape()](Web-JavaScript-Reference-Global_Objects-RegExp-escape--6c8a1d9282.md) · [RegExp.prototype.sticky](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/replaceall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/replaceall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.String.replaceAll`

## Reference text

The **`replaceAll()`** method of [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values returns a new string with all matches of a `pattern` replaced by a `replacement`. The `pattern` can be a string or a [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md), and the `replacement` can be a string or a function to be called for each match. The original string is left unchanged.

[MDN InteractiveExample — JavaScript Demo: String.prototype.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll)

```js interactive-example
const paragraph = "This dog's name is just Dog! Yes, that is the name.";

console.log(paragraph.replaceAll("name", "nickname"));
// Expected output: "This dog's nickname is just Dog! Yes, that is the nickname."

console.log(paragraph.replaceAll(/\bis\b/g, "was"));
// Expected output: "This dog's name was just Dog! Yes, that was the name."
```

## Syntax

```js-nolint
replaceAll(pattern, replacement)
```

### Parameters

- `pattern`
  - : Can be a string or an object with a [`Symbol.replace`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/replace) method — the typical example being a [regular expression](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md). Any value that doesn't have the `Symbol.replace` method will be coerced to a string.

    If `pattern` [is a regex](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md), then it must have the global (`g`) flag set, or a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.

- `replacement`
  - : Can be a string or a function. The replacement has the same semantics as that of [`String.prototype.replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md).

### Return value

A new string, with all matches of a pattern replaced by a replacement.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `pattern` [is a regex](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) that does not have the global (`g`) flag set (its [`flags`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/flags) property does not contain `"g"`).

## Description

This method does not mutate the string value it's called on. It returns a new string.

Unlike [`replace()`](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md), this method replaces all occurrences of a string, not just the first one. While it is also possible to use `replace()` with a global regex dynamically constructed with [`RegExp()`](Web-JavaScript-Reference-Global_Objects-RegExp-RegExp--992f0bdf64.md) to replace all instances of a string, this can have unintended consequences if the string contains special characters that have meaning in regular expressions (which might happen if the replacement string comes from user input). While you can mitigate this case using [RegExp.escape()](Web-JavaScript-Reference-Global_Objects-RegExp-escape--6c8a1d9282.md) to make the regular expression string into a literal pattern, it is simpler to pass the string to `replaceAll()` directly, without converting it to a regex.

<!-- cSpell:ignore acke -->

```js
function unsafeRedactName(text, name) {
  return text.replace(new RegExp(name, "g"), "[REDACTED]");
}
function semiSafeRedactName(text, name) {
  return text.replaceAll(name, "[REDACTED]");
}
function superSafeRedactName(text, name) {
  // only match at word boundaries
  return text.replaceAll(
    new RegExp(`\\b${RegExp.escape(name)}\\b`, "g"),
    "[REDACTED]",
  );
}

let report =
  "A hacker called ha.*er used special characters in their name to breach the system.";

console.log(unsafeRedactName(report, "ha.*er")); // "A [REDACTED]s in their name to breach the system."
console.log(semiSafeRedactName(report, "ha.*er")); // "A hacker called [REDACTED] used special characters in their name to breach the system."

report = "A hacker called acke breached the system.";

console.log(semiSafeRedactName(report, "acke")); // "A h[REDACTED]r called [REDACTED] breached the system."
console.log(superSafeRedactName(report, "acke")); // "A hacker called [REDACTED] breached the system."
```

If `pattern` is an object with a [`Symbol.replace`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/replace) method (including `RegExp` objects), that method is called with the target string and `replacement` as arguments. Its return value becomes the return value of `replaceAll()`. In this case the behavior of `replaceAll()` is entirely encoded by the `[Symbol.replace]()` method, and therefore will have the same result as `replace()` (apart from the extra input validation that the regex is global).

If the `pattern` is an empty string, the replacement will be inserted in between every UTF-16 code unit, similar to [`split()`](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) behavior.

```js
"xxx".replaceAll("", "_"); // "_x_x_x_"
```

For more information about how regex properties (especially the [sticky](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md) flag) interact with `replaceAll()`, see [`RegExp.prototype[Symbol.replace]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-replace--f59765e615.md).

## Examples

### Using replaceAll()

```js
"aabbcc".replaceAll("b", ".");
// 'aa..cc'
```

### Non-global regex throws

When using a regular expression search value, it must be global. This won't work:

```js example-bad
"aabbcc".replaceAll(/b/, ".");
// TypeError: replaceAll must be called with a global RegExp
```

This will work:

```js example-good
"aabbcc".replaceAll(/b/g, ".");
("aa..cc");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll)

## See also

- [Polyfill of `String.prototype.replaceAll` in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [es-shims polyfill of `String.prototype.replaceAll`](https://www.npmjs.com/package/string.prototype.replaceall)
- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) guide
- [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace)
- [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match)
- [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [RegExp.prototype.test()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/test)
