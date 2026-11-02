---
title: MDN — Intl.Locale
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3058e111845023d9157aca25adf67169700024b5eb269e64a6667e7a341114c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 675
---

# MDN — Intl.Locale

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.Locale() constructor](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) · [Intl.Locale.prototype.calendar](Web-JavaScript-Reference-Global_Objects-Intl-Locale-calendar--116f78bfec.md) · [Intl.Locale.prototype.caseFirst](Web-JavaScript-Reference-Global_Objects-Intl-Locale-caseFirst--0c41b1b190.md) · [Intl.Locale.prototype.collation](Web-JavaScript-Reference-Global_Objects-Intl-Locale-collation--814df01bcf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Intl.Locale`

## Reference text

The **`Intl.Locale`** object is a standard built-in property of the Intl object that represents a Unicode locale identifier.

[MDN InteractiveExample — JavaScript Demo: Intl.Locale](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale)

```js interactive-example
const korean = new Intl.Locale("ko", {
  script: "Kore",
  region: "KR",
  hourCycle: "h23",
  calendar: "gregory",
});

const japanese = new Intl.Locale("ja-Jpan-JP-u-ca-japanese-hc-h12");

console.log(korean.baseName, japanese.baseName);
// Expected output: "ko-Kore-KR" "ja-Jpan-JP"

console.log(korean.hourCycle, japanese.hourCycle);
// Expected output: "h23" "h12"
```

## Description

The **`Intl.Locale`** object was created to allow for easier manipulation of Unicode locales. Unicode represents locales with a string, called a _locale identifier_. The locale identifier consists of a _language identifier_ and _extension tags_. Language identifiers are the core of the locale, consisting of _language_, _script_, _region_, and _variants_ subtags. Additional information about the locale is stored in the optional _extension tags_. Extension tags hold information about locale aspects such as calendar type, clock type, and numbering system type.

Traditionally, the Intl API used strings to represent locales, just as Unicode does. This is a simple and lightweight solution that works well. Adding a Locale class, however, adds ease of parsing and manipulating the language, script, and region, as well as extension tags. The following properties of `Intl.Locale` correspond to Unicode locale identifier subtags:

| Property                                                     | Corresponding subtag               |
| ------------------------------------------------------------ | ---------------------------------- |
| [language](Web-JavaScript-Reference-Global_Objects-Intl-Locale-language--7a51e9cd84.md)               | Language ID, first part            |
| [script](Web-JavaScript-Reference-Global_Objects-Intl-Locale-script--6c86b159cd.md)                   | Language ID, part after `language` |
| [region](Web-JavaScript-Reference-Global_Objects-Intl-Locale-region--74e8891fdc.md)                   | Language ID, part after `script`   |
| [variants](Web-JavaScript-Reference-Global_Objects-Intl-Locale-variants--9e91c10e68.md)               | Language ID, part after `region`   |
| [calendar](Web-JavaScript-Reference-Global_Objects-Intl-Locale-calendar--116f78bfec.md)               | `ca` (extension)                   |
| [caseFirst](Web-JavaScript-Reference-Global_Objects-Intl-Locale-caseFirst--0c41b1b190.md)             | `kf` (extension)                   |
| [collation](Web-JavaScript-Reference-Global_Objects-Intl-Locale-collation--814df01bcf.md)             | `co` (extension)                   |
| [hourCycle](Web-JavaScript-Reference-Global_Objects-Intl-Locale-hourCycle--6c219874b7.md)             | `hc` (extension)                   |
| [numberingSystem](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numberingSyst--f0785f23fb.md) | `nu` (extension)                   |
| [numeric](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numeric--9af815e8a0.md)                 | `kn` (extension)                   |

The information above is exactly provided as-is when the `Locale` object is constructed, without consulting any external database. The `Intl.Locale` object additionally provides some methods that return information about the locale's real-world information, such as available calendars, collations, and numbering systems.

## Constructor

- [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md)
  - : Creates a new `Locale` object.

## Instance properties

These properties are defined on `Intl.Locale.prototype` and shared by all `Intl.Locale` instances.

- [Intl.Locale.prototype.baseName](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/baseName)
  - : Returns basic, core information about the `Locale` in the form of a substring of the complete data string.
- [Intl.Locale.prototype.calendar](Web-JavaScript-Reference-Global_Objects-Intl-Locale-calendar--116f78bfec.md)
  - : Returns the part of the `Locale` that indicates the Locale's calendar era.
- [Intl.Locale.prototype.caseFirst](Web-JavaScript-Reference-Global_Objects-Intl-Locale-caseFirst--0c41b1b190.md)
  - : Returns whether case is taken into account for the locale's collation rules.
- [Intl.Locale.prototype.collation](Web-JavaScript-Reference-Global_Objects-Intl-Locale-collation--814df01bcf.md)
  - : Returns the collation type for the `Locale`, which is used to order strings according to the locale's rules.
- [Intl.Locale.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Intl.Locale` instances, the initial value is the [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor.
- [Intl.Locale.prototype.hourCycle](Web-JavaScript-Reference-Global_Objects-Intl-Locale-hourCycle--6c219874b7.md)
  - : Returns the time keeping format convention used by the locale.
- [Intl.Locale.prototype.language](Web-JavaScript-Reference-Global_Objects-Intl-Locale-language--7a51e9cd84.md)
  - : Returns the language associated with the locale.
- [Intl.Locale.prototype.numberingSystem](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numberingSyst--f0785f23fb.md)
  - : Returns the numeral system used by the locale.
- [Intl.Locale.prototype.numeric](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numeric--9af815e8a0.md)
  - : Returns whether the locale has special collation handling for numeric characters.
- [Intl.Locale.prototype.region](Web-JavaScript-Reference-Global_Objects-Intl-Locale-region--74e8891fdc.md)
  - : Returns the region of the world (usually a country) associated with the locale.
- [Intl.Locale.prototype.script](Web-JavaScript-Reference-Global_Objects-Intl-Locale-script--6c86b159cd.md)
  - : Returns the script used for writing the particular language used in the locale.
- [Intl.Locale.prototype.variants](Web-JavaScript-Reference-Global_Objects-Intl-Locale-variants--9e91c10e68.md)
  - : Returns the variants subtags (such as different orthographies) associated with the locale.
- `Intl.Locale.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Intl.Locale"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Intl.Locale.prototype.getCalendars()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getCalendars--340b6fff7f.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of available calendar identifiers, according to the locale's rules.
- [Intl.Locale.prototype.getCollations()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getCollations--95f751cfea.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of the collation types for the `Locale`.
- [Intl.Locale.prototype.getHourCycles()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getHourCycles--b182e87b86.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of hour cycle identifiers, indicating either the 12-hour clock ("h12"), the Japanese 12-hour clock ("h11"), the 24-hour clock ("h23"), or the unused format "h24".
- [Intl.Locale.prototype.getNumberingSystems()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getNumberingS--2f8b8a20de.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of numbering system identifiers available according to the locale's rules.
- [Intl.Locale.prototype.getTextInfo()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/getTextInfo)
  - : Returns the part indicating the ordering of characters `ltr` (left-to-right) or `rtl` (right-to-left).
- [Intl.Locale.prototype.getTimeZones()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getTimeZones--b9f60320c3.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of time zone identifiers, associated with the `Locale`.
- [Intl.Locale.prototype.getWeekInfo()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getWeekInfo--0b88e33b98.md)
  - : Returns [UTS 35's Week Elements](https://www.unicode.org/reports/tr35/tr35-dates.html#Date_Patterns_Week_Elements) according to the locale rules.
- [Intl.Locale.prototype.maximize()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-maximize--1c3adc46e3.md)
  - : Gets the most likely values for the language, script, and region of the locale based on existing values.
- [Intl.Locale.prototype.minimize()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/minimize)
  - : Attempts to remove information about the locale that would be added by calling [maximize()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-maximize--1c3adc46e3.md).
- [Intl.Locale.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/toString)
  - : Returns the Locale's full locale identifier string.

## Examples

### Basic usage

At its very simplest, the [Intl.Locale()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-Locale--e0302155f6.md) constructor takes a locale identifier string as its argument:

```js
const us = new Intl.Locale("en-US");
```

### Using the Locale constructor with an options object

The constructor also takes an optional configuration object argument, which can contain any of several extension types. For example, set the [hourCycle](Web-JavaScript-Reference-Global_Objects-Intl-Locale-hourCycle--6c219874b7.md) property of the configuration object to your desired hour cycle type, and then pass it into the constructor:

```js
const us12hour = new Intl.Locale("en-US", { hourCycle: "h12" });
console.log(us12hour.hourCycle); // Prints "h12"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale)

## See also

- [Polyfill of `Intl.Locale` in FormatJS](https://formatjs.github.io/docs/polyfills/intl-locale/)
- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [Canonical Unicode Locale Identifiers](https://www.unicode.org/reports/tr35/#Canonical_Unicode_Locale_Identifiers) in the Unicode locale data markup language spec
