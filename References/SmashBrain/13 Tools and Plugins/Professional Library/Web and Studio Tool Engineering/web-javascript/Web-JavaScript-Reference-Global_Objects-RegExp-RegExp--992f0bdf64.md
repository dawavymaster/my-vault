---
title: MDN — RegExp() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/RegExp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03bb316282ad5ba39350d8cf597592589815c211a99a2ad89716b6f4be07497a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 707
---

# MDN — RegExp() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript Guide](Web-JavaScript-Guide--4706ca351b.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [RegExp.prototype.dotAll](Web-JavaScript-Reference-Global_Objects-RegExp-dotAll--f158878d2a.md) · [RegExp.prototype.global](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md) · [RegExp.prototype.hasIndices](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/RegExp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/regexp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/regexp/regexp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.RegExp.RegExp`

## Reference text

The **`RegExp()`** constructor creates [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) objects.

For an introduction to regular expressions, read the [Regular Expressions chapter](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) in the [JavaScript Guide](Web-JavaScript-Guide--4706ca351b.md).

[MDN InteractiveExample — JavaScript Demo: RegExp() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/RegExp)

```js interactive-example
const regex1 = /\w+/;
const regex2 = new RegExp("\\w+");

console.log(regex1);
// Expected output: /\w+/

console.log(regex2);
// Expected output: /\w+/

console.log(regex1 === regex2);
// Expected output: false
```

## Syntax

```js-nolint
new RegExp(pattern)
new RegExp(pattern, flags)
RegExp(pattern)
RegExp(pattern, flags)
```

> [!NOTE]
> `RegExp()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but sometimes with different effects. See [Return value](#return_value).

### Parameters

- `pattern`
  - : The text of the regular expression. This can also be another `RegExp` object.

- `flags` *[optional]*
  - : If specified, `flags` is a string that contains the flags to add. Alternatively, if a `RegExp` object is supplied for the `pattern`, the `flags` string will replace any of that object's flags (and `lastIndex` will be reset to `0`).

    `flags` may contain any combination of the following characters:
    - [`d` (indices)](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md)
      - : Generate indices for substring matches.
    - [`g` (global)](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md)
      - : Find all matches rather than stopping after the first match.
    - [`i` (ignore case)](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md)
      - : When matching, casing differences are ignored.
    - [`m` (multiline)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline)
      - : Treat beginning and end assertions (`^` and `$`) as working over multiple lines. In other words, match the beginning or end of _each_ line (delimited by `\n` or `\r`), not only the very beginning or end of the whole input string.
    - [`s` (dotAll)](Web-JavaScript-Reference-Global_Objects-RegExp-dotAll--f158878d2a.md)
      - : Allows `.` to match newlines.
    - [`u` (unicode)](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md)
      - : Treat `pattern` as a sequence of Unicode code points.
    - [`v` (unicodeSets)](Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md)
      - : An upgrade to the `u` flag that enables set notation in character classes as well as properties of strings.
    - [`y` (sticky)](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md)
      - : Matches only from the index indicated by the `lastIndex` property of this regular expression in the target string. Does not attempt to match from any later indexes.

### Return value

`RegExp(pattern)` returns `pattern` directly if all of the following are true:

- `RegExp()` is called without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md);
- [`pattern` is a regex](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md);
- `pattern.constructor === RegExp` (usually meaning it's not a subclass);
- `flags` is `undefined`.

In all other cases, calling `RegExp()` with or without `new` both create a new `RegExp` object. If `pattern` is a regex, the new object's [source](Web-JavaScript-Reference-Global_Objects-RegExp-source--f1e1e2adde.md) is `pattern.source`; otherwise, its source is `pattern` [coerced to a string](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). If the `flags` parameter is not `undefined`, the new object's [`flags`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/flags) is the parameter's value; otherwise, its `flags` is `pattern.flags` (if `pattern` is a regex).

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown in one of the following cases:
    - `pattern` cannot be parsed as a valid regular expression.
    - `flags` contains repeated characters or any character outside of those allowed.

## Examples

### Literal notation and constructor

There are two ways to create a `RegExp` object: a _literal notation_ and a _constructor_.

- The _literal notation_ takes a pattern between two slashes, followed by optional flags, after the second slash.
- The _constructor function_ takes either a string or a `RegExp` object as its first parameter and a string of optional flags as its second parameter.

The following three expressions create the same regular expression:

```js
/ab+c/i;
new RegExp(/ab+c/, "i"); // literal notation
new RegExp("ab+c", "i"); // constructor
```

Before regular expressions can be used, they have to be compiled. This process allows them to perform matches more efficiently. There are two ways to compile and get a `RegExp` object.

The literal notation results in compilation of the regular expression when the expression is evaluated. On the other hand, the constructor of the `RegExp` object, `new RegExp('ab+c')`, results in runtime compilation of the regular expression.

Use a string as the first argument to the `RegExp()` constructor when you want to [build the regular expression from dynamic input](#building_a_regular_expression_from_dynamic_inputs).

### Building a regular expression from dynamic inputs

```js
const breakfasts = ["bacon", "eggs", "oatmeal", "toast", "cereal"];
const order = "Let me get some bacon and eggs, please";

order.match(new RegExp(`\\b(${breakfasts.join("|")})\\b`, "g"));
// Returns ['bacon', 'eggs']
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/RegExp)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/RegExp)

## See also

- [Polyfill of many modern `RegExp` features (`dotAll`, `sticky` flags, named capture groups, etc.) in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) guide
- [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match)
- [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace)
