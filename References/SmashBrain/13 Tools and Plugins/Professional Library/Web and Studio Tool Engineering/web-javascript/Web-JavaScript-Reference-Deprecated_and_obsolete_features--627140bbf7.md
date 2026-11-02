---
title: MDN — Deprecated and obsolete features
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Deprecated_and_obsolete_features
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc2d8df4a8a6a79cf18328315d662f591f3e6109b74aa23bfa85e973b8407e16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2077
---

# MDN — Deprecated and obsolete features

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SyntaxError: for-in loop head declarations may not have initializers](Web-JavaScript-Reference-Errors-Invalid_for-in_initializer--e714e1f6e8.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Date.prototype.setFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setFullYear--60d60b0e95.md) · [Date.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleString--a16ad88566.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Deprecated_and_obsolete_features) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/deprecated_and_obsolete_features/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/deprecated_and_obsolete_features/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This page lists features of JavaScript that are deprecated (that is, still available but planned for removal) and obsolete (that is, no longer usable).

## Deprecated features

These deprecated features can still be used, but should be used with caution because they are not required to be implemented by every JavaScript engine. You should work to remove their use from your code.

Some of these deprecated features are listed in the [Annex B](https://tc39.es/ecma262/multipage/additional-ecmascript-features-for-web-browsers.html) section of the ECMAScript specification. This section is described as normative optional — that is, web browser hosts must implement these features, while non-web hosts may not. These features are likely stable because removing them will cause backward compatibility issues and break legacy websites. (JavaScript has the design goal of "don't break the web".) Still, they are not cross-platform portable and may not be supported by all analysis tools, so you are advised to not use them, as the introduction of Annex B states:

> … All of the language features and behaviors specified in this annex have one or more undesirable characteristics and in the absence of legacy usage would be removed from this specification. …
>
> … Programmers should not use or assume the existence of these features and behaviors when writing new ECMAScript code. …

Some others, albeit in the main spec body, are also marked as normative optional and should not be depended on.

### HTML comments

JavaScript source, if parsed as scripts, allows HTML-like comments, as if the script is part of a `<script>` tag.

The following is valid JavaScript when running in a web browser (or Node.js, which uses the V8 engine powering Chrome):

```js
<!-- comment
console.log("a"); <!-- another comment
console.log("b");
--> More comment
// Logs "a" and "b"
```

`<!--` and `-->` both act like `//`, i.e., starting line comments. `-->` is only valid at the start of a line (to avoid ambiguity with a postfix decrement followed by a greater than operator), while `<!--` can occur anywhere in the line.

### RegExp

The following properties are deprecated. This does not affect their use in [replacement strings](Web-JavaScript-Reference-Global_Objects-String-replace--47e5fe0666.md):

- [`$1–$9`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/n)
  - : Parenthesized substring matches, if any.
- [`input`, `$_`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/input)
  - : The string against which a regular expression is matched.
- [`lastMatch`, `$&`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastMatch)
  - : The last matched substring.
- [`lastParen`, `$+`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastParen)
  - : The last parenthesized substring match, if any.
- [`leftContext`, `` $` ``](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/leftContext)
  - : The substring preceding the most recent match.
- [`rightContext`, `$'`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/rightContext)
  - : The substring following the most recent match.

> [!WARNING]
> Avoid using these static properties, as they can cause [issues when interacting with external code](https://github.com/tc39/proposal-regexp-legacy-features/blob/master/subclass-restriction-motivation.md#legacy-static-properties-regexp1-etc)!

The [compile()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/compile) method is deprecated. Construct a new `RegExp` instance instead.

The following regex syntaxes are deprecated and only available in [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md). In Unicode-aware mode, they are all syntax errors:

- [Lookahead assertions](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) can have [quantifiers](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md).
- [Backreferences](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) that do not refer to an existing capturing group become [legacy octal escapes](#escape_sequences).
- In [character classes](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md), character ranges where one boundary is a character class makes the `-` become a literal character.
- An escape sequence that's not recognized becomes an ["identity escape"](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md).
- Escape sequences within [character classes](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) of the form `\cX` where `X` is a number or `_` are decoded in the same way as those with [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) letters: `\c0` is the same as `\cP` when taken modulo 32. In addition, if the form `\cX` is encountered anywhere where `X` is not one of the recognized characters, then the backslash is treated as a literal character.
- The sequence `\k` within a regex that doesn't have any [named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) is treated as an identity escape.
- The syntax characters `]`, `{`, and `}` may appear [literally](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md) without escaping if they cannot be interpreted as the end of a character class or quantifier delimiters.

### Function

- The [caller](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/caller) property of functions and the [`arguments.callee`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/callee) property are deprecated and unavailable in strict mode.
- Instead of accessing `arguments` as a property of a function, you should use the [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) object inside function closures.

### Object

- The [`Object.prototype.__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) accessors are deprecated. Use [`Object.getPrototypeOf`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf) and [`Object.setPrototypeOf`](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) instead. This does not apply to the `__proto__` literal key in object literals.
- The [`Object.prototype.__defineGetter__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineGetter__), [`Object.prototype.__defineSetter__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineSetter__), [`Object.prototype.__lookupGetter__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupGetter__), and [`Object.prototype.__lookupSetter__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupSetter__) methods are deprecated. Use [`Object.getOwnPropertyDescriptor`](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) and [`Object.defineProperty`](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) instead.

### String

- HTML wrapper methods like [String.prototype.fontsize](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/fontsize) and [String.prototype.big](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/big).
- [String.prototype.substr](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/substr) probably won't be removed anytime soon, but it's defined in Annex B and hence normative optional.
- `String.prototype.trimLeft` and `String.prototype.trimRight` should be replaced with [String.prototype.trimStart](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/trimStart) and [String.prototype.trimEnd](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/trimEnd).

### Date

- The [getYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getYear) and [setYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setYear) methods are affected by the Year-2000-Problem and have been subsumed by [getFullYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getFullYear) and [setFullYear](Web-JavaScript-Reference-Global_Objects-Date-setFullYear--60d60b0e95.md).
- The `toGMTString()` method is deprecated. Use [toUTCString()](Web-JavaScript-Reference-Global_Objects-Date-toUTCString--60a4eb6e3d.md) instead.

### Escape sequences

- Octal escape sequences (\ followed by one, two, or three octal digits) are deprecated in string and regular expression literals.
- The [escape()](Web-JavaScript-Reference-Global_Objects-RegExp-escape--6c8a1d9282.md) and [unescape()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/unescape) functions are deprecated. Use [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md), [encodeURIComponent()](Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md), [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md), or [decodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent) to encode and decode escape sequences for special characters.

### Statements

The [`with`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with) statement is deprecated and unavailable in strict mode.

Initializers in `var` declarations of [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loops headers are deprecated and produce [syntax errors](Web-JavaScript-Reference-Errors-Invalid_for-in_initializer--e714e1f6e8.md) in strict mode. The initializer expression is evaluated and assigned to the variable, but the value would be immediately reassigned on the first iteration of the loop.

Normally, the `catch` block of a [`try...catch`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md) statement cannot contain any variable declaration with the same name as the variables bound in the `catch()`. An extension grammar allows the `catch` block to contain a [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md) declared variable with the same name as the `catch`-bound identifier, but only if the `catch` binding is a simple identifier, not a [destructuring pattern](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md). However, this variable's initialization and assignment would only act on the `catch`-bound identifier, instead of the upper scope variable, and the behavior could be confusing.

```js
var a = 2;
try {
  throw new Error();
} catch (a) {
  var a = 1; // This 1 is assigned to the caught `a`, not the outer `a`.
}
console.log(a); // 2

try {
  throw new Error();
  // Note: identifier changed to `err` to avoid conflict with
  // the inner declaration of `a`.
} catch (err) {
  var a = 1; // This 1 is assigned to the upper-scope `a`.
}
console.log(a); // 1
```

This is listed in Annex B of the spec and hence may not be implemented everywhere. Avoid any name conflicts between the `catch`-bound identifier and variables declared in the `catch` block.

## Obsolete features

These obsolete features have been entirely removed from JavaScript and can no longer be used as of the indicated version of JavaScript.

### RegExp

The following are now properties of `RegExp` instances, no longer of the `RegExp` constructor:

| Property                                                           | Description                                                                                                        |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| [global](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md)                              | Whether or not to test the regular expression against all possible matches in a string, or only against the first. |
| [ignoreCase](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md)                      | Whether or not to ignore case while attempting a match in a string.                                                |
| [lastIndex](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md)                        | The index at which to start the next match.                                                                        |
| [multiline](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline) (also via `RegExp.$*`) | Whether or not to search in strings across multiple lines.                                                         |
| [source](Web-JavaScript-Reference-Global_Objects-RegExp-source--f1e1e2adde.md)                              | The text of the pattern.                                                                                           |

The `valueOf()` method is no longer specialized for `RegExp`. It uses [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf), which returns itself.

### Function

- Functions' `arity` property is obsolete. Use [`length`](Web-JavaScript-Reference-Global_Objects-Function-length--0299b6694a.md) instead.

### Object

| Property                     | Description                                                                                                    | Alternative                                                                                                                                                                          |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `__count__`                  | Returns the number of enumerable properties directly available on a user-defined object.                       | [`Object.keys()`](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)                                                                                                   |
| `__parent__`                 | Points to an object's context.                                                                                 | No direct replacement                                                                                                                                                                |
| `__iterator__`               | Used with [legacy iterators](#legacy_generator_and_iterator).                                                  | [`Symbol.iterator`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) and the new [iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) |
| `__noSuchMethod__`           | A method called when a non-existent property is called as method.                                              | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)                                                                                                                                                                  |
| `Object.prototype.eval()`    | Evaluates a string of JavaScript code in the context of the specified object.                                  | No direct replacement                                                                                                                                                                |
| `Object.observe()`           | Asynchronously observing the changes to an object.                                                             | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)                                                                                                                                                                  |
| `Object.unobserve()`         | Remove observers.                                                                                              | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)                                                                                                                                                                  |
| `Object.getNotifier()`       | Create a notifier object that allows you to synthetically trigger a change observable with `Object.observe()`. | No direct replacement                                                                                                                                                                |
| `Object.prototype.watch()`   | Attach a handler callback to a property that gets called when the property is assigned.                        | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)                                                                                                                                                                  |
| `Object.prototype.unwatch()` | Remove watch handlers on a property.                                                                           | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)                                                                                                                                                                  |

### String

- Non-standard String generic methods like `String.slice(myStr, 0, 12)`, `String.replace(myStr, /\./g, "!")`, etc. have been introduced in Firefox 1.5 (JavaScript 1.6), deprecated in Firefox 53, and removed in Firefox 68. You can use methods on [String.prototype](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) together with [Function.call](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) instead.
- `String.prototype.quote` is removed from Firefox 37.
- Non-standard `flags` parameter in [String.prototype.search](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/search), [String.prototype.match](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match), and [String.prototype.replace](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace) are obsolete.

### WeakMap

- `WeakMap.prototype.clear()` was added in Firefox 20 and removed in Firefox 46. It is not possible to traverse all keys in a [`WeakMap`](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md).

### Date

- `Date.prototype.toLocaleFormat()`, which used a format string in the same format expected by the `strftime()` function in C, is obsolete. Use [`toLocaleString()`](Web-JavaScript-Reference-Global_Objects-Date-toLocaleString--a16ad88566.md) or [`Intl.DateTimeFormat`](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) instead.

### Array

- Non-standard Array generic methods like `Array.slice(myArr, 0, 12)`, `Array.forEach(myArr, myFn)`, etc. have been introduced in Firefox 1.5 (JavaScript 1.6), deprecated in Firefox 68, and removed in Firefox 71. You can use methods on [Array.prototype](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) together with [Function.call](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) instead.

| Property            | Description                                 | Alternative         |
| ------------------- | ------------------------------------------- | ------------------- |
| `Array.observe()`   | Asynchronously observing changes to Arrays. | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) |
| `Array.unobserve()` | Remove observers.                           | [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) |

### Number

- `Number.toInteger()` is obsolete. Use [`Math.floor`](Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md), [`Math.round`](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md), or other methods instead.

### Proxy

- `Proxy.create` and `Proxy.createFunction` are obsolete. Use the [Proxy()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) constructor instead.
- The following traps are obsolete:
  - `hasOwn` ([bug 980565](https://bugzil.la/980565), Firefox 33).
  - `getEnumerablePropertyKeys` ([bug 783829](https://bugzil.la/783829), Firefox 37)
  - `getOwnPropertyNames` ([bug 1007334](https://bugzil.la/1007334), Firefox 33)
  - `keys` ([bug 1007334](https://bugzil.la/1007334), Firefox 33)

### ParallelArray

- `ParallelArray` is obsolete.

### Statements

- `for each...in` is obsolete. Use [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) instead.
- let blocks and let expressions are obsolete.
- Expression closures (`function () 1` as a shorthand of `function () { return 1; }`) are obsolete. Use regular [functions](Web-JavaScript-Reference-Operators-function--a458c48745.md) or [arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) instead.

### Acquiring source text

The `toSource()` methods of arrays, numbers, strings, etc. and the `uneval()` global function are obsolete. Use [`toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md), or write your own serialization method instead.

### Legacy generator and iterator

Legacy generator function statements and legacy generator function expressions are removed. The legacy generator function syntax reuses the `function` keyword, which automatically becomes a generator function when there are one or more `yield` expressions in the body — this is now a syntax error. Use [`function*` statements](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md) and [`function*` expressions](Web-JavaScript-Reference-Operators-function--aad340ad72.md) instead.

Array comprehensions and generator comprehensions are removed.

```js-nolint
// Legacy array comprehensions
[for (x of iterable) x]
[for (x of iterable) if (condition) x]
[for (x of iterable) for (y of iterable) x + y]

// Legacy generator comprehensions
(for (x of iterable) x)
(for (x of iterable) if (condition) x)
(for (x of iterable) for (y of iterable) x + y)
```

Firefox, prior to version 26, implemented another iterator protocol that is similar to the standard [Iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). An object is a legacy iterator when it implements a `next()` method, which produces a value on each call and throws a `StopIteration` object at the end of iteration. This legacy iterator protocol differs from the standard iterator protocol:

- The value was returned directly as the return value of calls to `next()`, instead of the `value` property of the `IteratorResult` object.
- Iteration termination was expressed by throwing a `StopIteration` object, instead of through the `done` property of the `IteratorResult` object.

This feature, along with the `StopIteration` global constructor, was removed in Firefox 58+. For future-facing usages, consider using [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loops and the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

### Sharp variables

Sharp variables are obsolete. To create circular structures, use temporary variables instead.
