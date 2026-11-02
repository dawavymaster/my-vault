---
title: MDN — String.prototype.localeCompare()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/localeCompare
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5eea6af11d9bc7be4c75fb312b7381a7c967bf588317c6c51f139b2bf77d44a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 583
---

# MDN — String.prototype.localeCompare()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md) · [Intl.Collator() constructor](Web-JavaScript-Reference-Global_Objects-Intl-Collator-Collator--eb8b4798d1.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/localeCompare) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/localecompare/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/localecompare/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.String.localeCompare`

## Reference text

The **`localeCompare()`** method of [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values returns a number indicating whether this string comes before, or after, or is the same as the given string in sort order. In implementations with [`Intl.Collator` API](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md) support, this method delegates to `Intl.Collator`.

When comparing large numbers of strings, such as in sorting large arrays, it is better to create an [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md) object and use the function provided by its [compare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator/compare) method.

[MDN InteractiveExample — JavaScript Demo: String.prototype.localeCompare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/localeCompare)

```js interactive-example
const a = "réservé"; // With accents, lowercase
const b = "RESERVE"; // No accents, uppercase

console.log(a.localeCompare(b));
// Expected output: 1
console.log(a.localeCompare(b, "en", { sensitivity: "base" }));
// Expected output: 0
```

## Syntax

```js-nolint
localeCompare(compareString)
localeCompare(compareString, locales)
localeCompare(compareString, locales, options)
```

### Parameters

The `locales` and `options` parameters customize the behavior of the function and let applications specify the language whose formatting conventions should be used.

In implementations that support the [`Intl.Collator` API](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md), these parameters correspond exactly to the [`Intl.Collator()`](Web-JavaScript-Reference-Global_Objects-Intl-Collator-Collator--eb8b4798d1.md) constructor's parameters. Implementations without `Intl.Collator` support are asked to ignore both parameters, making the comparison result returned entirely implementation-dependent — it's only required to be _consistent_.

- `compareString`
  - : The string against which the `referenceStr` is compared. All values are [coerced to strings](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), so omitting it or passing `undefined` causes `localeCompare()` to compare against the string `"undefined"`, which is rarely what you want.
- `locales` *[optional]*
  - : A string with a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), or an array of such strings. Corresponds to the [`locales`](Web-JavaScript-Reference-Global_Objects-Intl-Collator-Collator--eb8b4798d1.md) parameter of the `Intl.Collator()` constructor.

    In implementations without `Intl.Collator` support, this parameter is ignored and the host's locale is usually used.

- `options` *[optional]*
  - : An object adjusting the output format. Corresponds to the [`options`](Web-JavaScript-Reference-Global_Objects-Intl-Collator-Collator--eb8b4798d1.md) parameter of the `Intl.Collator()` constructor.

    In implementations without `Intl.Collator` support, this parameter is ignored.

See the [`Intl.Collator()` constructor](Web-JavaScript-Reference-Global_Objects-Intl-Collator-Collator--eb8b4798d1.md) for details on the `locales` and `options` parameters and how to use them.

### Return value

A **negative** number if `referenceStr` occurs before `compareString`; **positive** if the `referenceStr` occurs after `compareString`; `0` if they are equivalent.

In implementations with `Intl.Collator`, this is equivalent to `new Intl.Collator(locales, options).compare(referenceStr, compareString)`.

## Description

Returns an integer indicating whether the `referenceStr` comes
before, after or is equivalent to the `compareString`.

- Negative when the `referenceStr` occurs before
  `compareString`
- Positive when the `referenceStr` occurs after
  `compareString`
- Returns `0` if they are equivalent

> [!WARNING]
> Do not rely on exact return values of `-1` or `1`!
>
> Negative and positive integer results vary between browsers (as well as between
> browser versions) because the ECMAScript specification only mandates negative and positive
> values. Some browsers may return `-2` or `2`, or even some other
> negative or positive value.

## Examples

### Using localeCompare()

```js
// The letter "a" is before "c" yielding a negative value
"a".localeCompare("c"); // -2 or -1 (or some other negative value)

// Alphabetically the word "check" comes after "against" yielding a positive value
"check".localeCompare("against"); // 2 or 1 (or some other positive value)

// "a" and "a" are equivalent yielding a neutral value of zero
"a".localeCompare("a"); // 0
```

### Sort an array

`localeCompare()` enables case-insensitive sorting for an array.

```js
const items = ["réservé", "Premier", "Cliché", "communiqué", "café", "Adieu"];
items.sort((a, b) => a.localeCompare(b, "fr", { ignorePunctuation: true }));
// ['Adieu', 'café', 'Cliché', 'communiqué', 'Premier', 'réservé']
```

### Check browser support for extended arguments

The `locales` and `options` arguments are
not supported in all browsers yet.

To check whether an implementation supports them, use the `"i"` argument (a
requirement that illegal language tags are rejected) and look for a
[RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) exception:

```js
function localeCompareSupportsLocales() {
  try {
    "foo".localeCompare("bar", "i");
  } catch (e) {
    return e.name === "RangeError";
  }
  return false;
}
```

### Using locales

The results provided by `localeCompare()` vary between languages. In order
to get the sort order of the language used in the user interface of your application,
make sure to specify that language (and possibly some fallback languages) using the
`locales` argument:

```js
console.log("ä".localeCompare("z", "de")); // a negative value: in German, ä sorts before z
console.log("ä".localeCompare("z", "sv")); // a positive value: in Swedish, ä sorts after z
```

### Using options

The results provided by `localeCompare()` can be customized using the
`options` argument:

```js
// in German, ä has a as the base letter
console.log("ä".localeCompare("a", "de", { sensitivity: "base" })); // 0

// in Swedish, ä and a are separate base letters
console.log("ä".localeCompare("a", "sv", { sensitivity: "base" })); // a positive value
```

### Numeric sorting

```js
// by default, "2" > "10"
console.log("2".localeCompare("10")); // 1

// numeric using options:
console.log("2".localeCompare("10", undefined, { numeric: true })); // -1

// numeric using locales tag:
console.log("2".localeCompare("10", "en-u-kn-true")); // -1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/localeCompare)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/localeCompare)

## See also

- [`Intl.Collator`](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md)
