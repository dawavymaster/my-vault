---
title: MDN — Intl.Locale.prototype.collation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/collation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 467dc578833a15440f5bc0e0c999dfea46f167befed5842cd630c3037a64589d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — Intl.Locale.prototype.collation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) · [Intl.Locale() constructor](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) · [Intl.Locale.prototype.getCollations()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getCollations--95f751cfea.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/collation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/collation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/collation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.Intl.Locale.collation`

## Reference text

The **`collation`** accessor property of [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) instances returns the [collation type](https://www.unicode.org/reports/tr35/tr35-collation.html#CLDR_Collation) for this locale, which is used to order strings according to the locale's rules.

## Description

Collation is the process of ordering strings of characters. It is used whenever strings must be sorted and placed into a certain order, from search query results to ordering records in a database. While the idea of placing strings in order might seem trivial, the idea of order can vary from region to region and language to language. For a list of supported collation types, see [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md).

The `collation` property's value is set at construction time, either through the `co` key of the locale identifier or through the `collation` option of the [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor. The latter takes priority if they are both present; and if neither is present, the property has value `undefined`.

The set accessor of `collation` is `undefined`. You cannot change this property directly.

## Examples

Like other locale subtags, the collation type can be added to the [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) object via the locale string, or a configuration object argument to the constructor.

### Adding a collation type via the locale string

In the [Unicode locale string spec](https://www.unicode.org/reports/tr35/), `collation` is an "extension subtag". These subtags add additional data about the locale, and are added to locale identifiers using the `-u` extension key. To add the collation type to the initial locale identifier string passed into the [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor, first add the `-u` extension key if it doesn't exist. Next, add the `-co` extension to indicate that you are adding a collation type. Finally, add the collation type.

```js
const locale = new Intl.Locale("zh-Hant-u-co-zhuyin");
console.log(locale.collation); // "zhuyin"
```

### Adding a collation type via the configuration object argument

The [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor has an optional configuration object argument, which can contain any of several extension types, including collation types. Set the `collation` property of the configuration object to your desired collation type, and then pass it into the constructor.

```js
const locale = new Intl.Locale("zh-Hant", { collation: "zhuyin" });
console.log(locale.collation); // "zhuyin"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/collation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/collation)

## See also

- [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md)
- [`Intl.Locale.prototype.getCollations()`](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getCollations--95f751cfea.md)
