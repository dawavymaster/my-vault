---
title: MDN — Intl.PluralRules.prototype.selectRange()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules/selectRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d30238e7f0e10040d09b864f7f98a2eabd95ec0a22c7de49b33abbaa5c87abd1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — Intl.PluralRules.prototype.selectRange()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules/selectRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/pluralrules/selectrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/pluralrules/selectrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.PluralRules.selectRange`

## Reference text

The **`selectRange()`** method of [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md) instances receives two values and returns a string indicating which plural rule to use for locale-aware formatting of the indicated range.

## Syntax

```js-nolint
selectRange(startRange, endRange)
```

### Parameters

- `startRange`
  - : A number representing the start of the range.
- `endRange`
  - : A number representing the end of the range.

### Return value

A string representing the pluralization category of the specified range.
This can be one of `zero`, `one`, `two`, `few`, `many` or `other`, that are relevant for the locale whose localization is specified in [LDML Language Plural Rules](https://www.unicode.org/cldr/charts/43/supplemental/language_plural_rules.html).

## Description

This function selects a pluralization category according to the locale and formatting options of an [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md) object.

Conceptually the behavior is the same as getting plural rules for a single cardinal or ordinal number.
Languages have one or more forms for describing ranges, and this method returns the appropriate form given the supplied locale and formatting options.
In English there is only one plural form, such as "1–10 apples", and the method will return `other`.
Other languages can have many forms.

## Examples

### Using selectRange()

```js
new Intl.PluralRules("sl").selectRange(102, 201); // 'few'

new Intl.PluralRules("pt").selectRange(102, 102); // 'other'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules/selectRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules/selectRange)

## See also

- [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md)
