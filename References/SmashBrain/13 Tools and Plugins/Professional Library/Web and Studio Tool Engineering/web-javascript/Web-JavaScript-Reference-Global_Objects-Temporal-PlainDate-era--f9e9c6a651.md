---
title: MDN — Temporal.PlainDate.prototype.era
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/era
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d274482ce0c78494b85b3988bd7acc58247dfa1ef63b8d0fe568d3d70e054639
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 574
---

# MDN — Temporal.PlainDate.prototype.era

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md) · [Temporal.PlainDate.prototype.eraYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-eraYea--81647bcc61.md) · [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/era) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/era/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/era/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.Temporal.PlainDate.era`

## Reference text

The **`era`** accessor property of [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) instances returns a calendar-specific lowercase string representing the era of this date, or `undefined` if the calendar does not use eras (e.g., ISO 8601). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. It is [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For Gregorian, it is either `"ce"` or `"bce"`.

## Value

All [specified calendars](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) have eras fully defined by the spec.

- The following calendars have a single era:
  - `buddhist`: `"be"`
  - `coptic`: `"am"`
  - `ethioaa`: `"aa"`
  - `hebrew`: `"am"`
  - `indian`: `"shaka"`
  - `persian`: `"ap"`
- The following calendars have two eras. One is the _epoch era_, in which `eraYear` starts at 1 and is the same as [year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md). The other is the inverse era, in which `eraYear` also starts at 1 and is equal to `1 - year` (so `eraYear: 1` corresponds to year `0`, `eraYear: 2` to year `-1`, etc.):
  - `gregory`: epoch era `"ce"`, inverse era `"bce"`
  - `islamic-civil`, `islamic-tbla`, `islamic-umalqura`: epoch era `"ah"`, inverse era `"bh"`
  - `roc`: epoch era `"roc"`, inverse era `"broc"`
- The `ethiopic` calendar has an `"am"` era which is the epoch era. Years before `1` belong to the `"aa"` era, whose `eraYear` is equal to `year - 5500` (so `eraYear: -1000` corresponds to year `-6500`, `eraYear: 1` corresponds to year `-5499`, up to `eraYear: 5500` as year `0`).
- The `japanese` calendar adds an era for each new emperor, so the output year and era for a future date may not match the input year and era when your code runs on a future engine version, and we won't enumerate them here. Each era's year starts at 1. It is also the only calendar known to have eras starting in the middle of a year, which means that the same `year` may correspond to different `(era, eraYear)` pairs depending on the month and day.

  > [!WARNING]
  > As of October 2025, in the `japanese` calendar, dates prior to 1868-10-23 ISO (the start date of the year 1 Meiji) don't work as expected in browsers in two ways. First, [CLDR had the wrong start date for the Meiji era](https://unicode-org.atlassian.net/browse/CLDR-11375), which causes calendar implementations to extend the Meiji era further to the past than it actually did. Second, the upcoming [Intl era and monthCode Proposal](https://tc39.es/proposal-intl-era-monthcode/) specifies that dates prior to 1873-01-01 ISO should use Gregorian eras, but browsers have traditionally used approximations of prior Japanese eras instead. The `japanese` calendar was taken into use on January 1, 6 Meiji / 1873-01-01 ISO, so these problems only affect proleptic dates.

- Other [specified calendars](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md): `chinese`, `dangi`, `iso8601`, don't use eras and return `undefined`.

The set accessor of `era` is `undefined`. You cannot change this property directly. Use the [with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md) method to create a new `Temporal.PlainDate` object with the desired new value. When setting eras, the `"ad"` and `"bc"` aliases are also accepted for the `"ce"` and `"bce"` eras of the `gregory` or `japanese` calendars.

> [!NOTE]
> This string is not intended for display to users. Use [toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md) with the appropriate options to get a localized string.

## Examples

### Using era

```js
const date = Temporal.PlainDate.from("2021-07-01"); // ISO 8601 calendar
console.log(date.era); // undefined

const date2 = Temporal.PlainDate.from("2021-07-01[u-ca=gregory]");
console.log(date2.era); // ce

const date3 = Temporal.PlainDate.from("-002021-07-01[u-ca=gregory]");
console.log(date3.era); // bce

const date4 = Temporal.PlainDate.from("2021-07-01[u-ca=japanese]");
console.log(date4.era); // reiwa
```

### Changing era

You can only set `era` for calendars that support them. For example, the ISO 8601 calendar does not have eras. Note that you must provide `era` and `eraYear` together.

```js
const date = Temporal.PlainDate.from("2021-07-01[u-ca=gregory]");
const newDate = date.with({ era: "bc", eraYear: 100 });
console.log(newDate.toString()); // -000099-07-01[u-ca=gregory]

const date2 = Temporal.PlainDate.from("2021-07-01[u-ca=japanese]");
const newDate2 = date2.with({ era: "meiji", eraYear: 1 });
console.log(newDate2.toString()); // 1868-07-01[u-ca=japanese]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/era)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/era)

## See also

- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)
- [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md)
- [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)
- [Temporal.PlainDate.prototype.year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md)
- [Temporal.PlainDate.prototype.eraYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-eraYea--81647bcc61.md)
