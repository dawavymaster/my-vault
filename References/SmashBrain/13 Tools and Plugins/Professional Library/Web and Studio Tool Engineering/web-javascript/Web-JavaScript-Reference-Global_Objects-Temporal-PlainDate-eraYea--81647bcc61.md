---
title: MDN — Temporal.PlainDate.prototype.eraYear
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/eraYear
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3619d6dab167d869c4ebbca084313563ef845e40af1a176019ad540308c4e30f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — Temporal.PlainDate.prototype.eraYear

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md) · [Temporal.PlainDate.prototype.era](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-era--f9e9c6a651.md) · [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md) · [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/eraYear) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/erayear/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/erayear/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.Temporal.PlainDate.eraYear`

## Reference text

The **`eraYear`** accessor property of [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) instances returns a non-negative integer representing the year of this date within the era, or `undefined` if the calendar does not use eras (e.g., ISO 8601). The year index usually starts from 1 (more common) or 0, and years in an era can decrease with time (e.g., Gregorian BCE). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. It is [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.

Unlike `year`, `era` and `eraYear` may change in the middle of a calendar year. For example, Japan started the Reiwa era on May 1, 2019, so dates from 2019-01-01 to 2019-04-30 have `{ era: "heisei", eraYear: 31 }`, and dates from 2019-05-01 onwards have `{ era: "reiwa", eraYear: 1 }`, but the `year` is always 2019 (because the Japanese calendar uses the ISO 8601 year as the arithmetic year).

For more information about the values of `era` and `eraYear` for different calendars, see the [era](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-era--f9e9c6a651.md) property.

The set accessor of `eraYear` is `undefined`. You cannot change this property directly. Use the [with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md) method to create a new `Temporal.PlainDate` object with the desired new value.

## Examples

### Using eraYear

```js
const date = Temporal.PlainDate.from("2021-07-01"); // ISO 8601 calendar
console.log(date.eraYear); // undefined

const date2 = Temporal.PlainDate.from("2021-07-01[u-ca=gregory]");
console.log(date2.eraYear); // 2021

const date3 = Temporal.PlainDate.from("-002021-07-01[u-ca=gregory]");
console.log(date3.eraYear); // 2022; 0000 is used for the year 1 BC

const date4 = Temporal.PlainDate.from("2021-07-01[u-ca=japanese]");
console.log(date4.eraYear); // 3
```

### Changing eraYear

You can only set `eraYear` for calendars that support them. For example, the ISO 8601 calendar does not have eras. Note that you must provide `era` and `eraYear` together.

```js
const date = Temporal.PlainDate.from("2021-07-01[u-ca=gregory]");
const newDate = date.with({ era: "bc", eraYear: 100 });
console.log(newDate.toString()); // -000099-07-01[u-ca=gregory]

const date2 = Temporal.PlainDate.from("2021-07-01[u-ca=japanese]");
const newDate2 = date2.with({ era: "meiji", eraYear: 1 });
console.log(newDate2.toString()); // 1868-07-01[u-ca=japanese]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/eraYear)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/eraYear)

## See also

- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)
- [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md)
- [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)
- [Temporal.PlainDate.prototype.year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md)
- [Temporal.PlainDate.prototype.era](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-era--f9e9c6a651.md)
