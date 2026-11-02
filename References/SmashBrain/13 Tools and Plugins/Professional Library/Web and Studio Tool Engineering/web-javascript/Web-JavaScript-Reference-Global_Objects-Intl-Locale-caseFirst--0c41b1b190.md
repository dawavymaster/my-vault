---
title: MDN — Intl.Locale.prototype.caseFirst
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/caseFirst
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68b98b73c6ab7d73bb6df75c787abed6a13d78063531e5a36586453e4db433d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
---

# MDN — Intl.Locale.prototype.caseFirst

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) · [Intl.Locale() constructor](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/caseFirst) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/casefirst/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/casefirst/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.Intl.Locale.caseFirst`

## Reference text

The **`caseFirst`** accessor property of [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) instances returns whether case is taken into account for this locale's collation rules.

## Description

A locale's collation rules are used to determine how strings are ordered in that locale. Certain locales use a character's case (UPPERCASE or lowercase) in the collation process. This additional rule can be expressed in an [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) object's `caseFirst` property. There are 3 values that the `caseFirst` property can have, outlined in the table below.

| Value   | Description                                |
| ------- | ------------------------------------------ |
| `upper` | Upper case to be sorted before lower case. |
| `lower` | Lower case to be sorted before upper case. |
| `false` | No special case ordering.                  |

The `caseFirst` property's value is set at construction time, either through the `kf` key of the locale identifier or through the `caseFirst` option of the [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor. The latter takes priority if they are both present; and if neither is present, the property has value `undefined`.

The set accessor of `caseFirst` is `undefined`. You cannot change this property directly.

## Examples

Like other locale subtags, the `caseFirst` value can be added to the [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) object via the locale string, or a configuration object argument to the constructor.

### Adding a caseFirst value via the locale string

In the [Unicode locale string spec](https://www.unicode.org/reports/tr35/), `caseFirst` is an "extension subtag". These subtags add additional data about the locale, and are added to locale identifiers using the `-u` extension key. To add the `caseFirst` value to the initial locale identifier string passed into the [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor, first add the `-u` extension key if it doesn't exist. Next, add the `-kf` extension to indicate that you are adding a value for `caseFirst`. Finally, add the `caseFirst` value.

```js
const locale = new Intl.Locale("fr-Latn-FR-u-kf-upper");
console.log(locale.caseFirst); // "upper"
```

### Adding a caseFirst value via the configuration object argument

The [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor has an optional configuration object argument, which can contain any of several extension types, including `caseFirst`. Set the `caseFirst` property of the configuration object to your desired `caseFirst` value, and then pass it into the constructor.

```js
const locale = new Intl.Locale("en-Latn-US", { caseFirst: "lower" });
console.log(locale.caseFirst); // "lower"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/caseFirst)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/caseFirst)

## See also

- [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md)
- [Unicode case first collation spec](https://github.com/unicode-org/cldr/blob/main/common/bcp47/collation.xml#L49)
