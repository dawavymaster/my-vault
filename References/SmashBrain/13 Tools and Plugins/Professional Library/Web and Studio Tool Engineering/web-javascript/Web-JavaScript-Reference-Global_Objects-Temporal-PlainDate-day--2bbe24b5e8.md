---
title: MDN — Temporal.PlainDate.prototype.day
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/day
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa5991175679e78fc02449df9e0961b261c99c934979d1013bd4b99f9f068105
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 320
---

# MDN — Temporal.PlainDate.prototype.day

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md) · [Temporal.PlainDate.prototype.dayOfWeek](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfW--6fbb674a77.md) · [Temporal.PlainDate.prototype.dayOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfY--5e3446361e.md) · [Temporal.PlainDate.prototype.month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/day) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/day/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/day/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-accessor-property`
- browser-compat: `javascript.builtins.Temporal.PlainDate.day`

## Reference text

The **`day`** accessor property of [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) instances returns a positive integer representing the 1-based day index in the month of this date, which is the same day number you would see on a calendar. It is [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.

It generally starts at 1 and is continuous, but not always. If you want to loop through all the days in a month, first use [with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md) with `{ day: 1 }` (which sets to the beginning of the month, even if the actual number is not `1`), then repeatedly use [add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md) with `{ days: 1 }`, until the month changes.

> [!NOTE]
> Usually, the day index only changes when transitioning from one calendar system into another, such as [from the Julian to the Gregorian calendar](https://en.wikipedia.org/wiki/Adoption_of_the_Gregorian_calendar). In practice, all currently built-in calendars are [proleptic](https://en.wikipedia.org/wiki/Proleptic_Gregorian_calendar), meaning the calendar system is extended indefinitely into the past and future. Assuming `day` is non-continuous guards against future introductions of non-proleptic calendars.

The set accessor of `day` is `undefined`. You cannot change this property directly. Use the [with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md) method to create a new `Temporal.PlainDate` object with the desired new value.

## Examples

### Using day

```js
const date = Temporal.PlainDate.from("2021-07-01"); // ISO 8601 calendar
console.log(date.day); // 1

const date2 = Temporal.PlainDate.from("2021-07-01[u-ca=chinese]");
console.log(date2.day); // 22; it is May 22 in the Chinese calendar
```

### Looping through all days in a month

```js
const month = Temporal.PlainDate.from("2021-07-14"); // An arbitrary date in the month
for (
  let day = month.with({ day: 1 });
  day.month === month.month;
  day = day.add({ days: 1 })
) {
  console.log(day.day);
}
```

### Changing day

```js
const date = Temporal.PlainDate.from("2021-07-01");
const newDate = date.with({ day: 15 });
console.log(newDate.toString()); // 2021-07-15
```

You can also use [add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md) or [subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md) to move a certain number of days from the current date.

```js
const date = Temporal.PlainDate.from("2021-07-01");
const newDate = date.add({ days: 14 });
console.log(newDate.toString()); // 2021-07-15
```

By default, `with()` constrains the day to the range of valid values. So you can use `{ day: 1 }` to set the day to the first day of the month, even if the first day does not have the number `1`. Similarly, the following will set the day to the last day of the month:

```js
const date = Temporal.PlainDate.from("2021-07-01");
const lastDay = date.with({ day: Number.MAX_VALUE }); // 2021-07-31
```

> [!NOTE]
> Avoid using [daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInMonth) to set the day to the last day of the month. The last day of the month is not always the same as the number of days in the month, in the rare case where a month may have a few days skipped.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/day)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/day)

## See also

- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)
- [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md)
- [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)
- [Temporal.PlainDate.prototype.year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md)
- [Temporal.PlainDate.prototype.month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md)
- [Temporal.PlainDate.prototype.daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInMonth)
- [Temporal.PlainDate.prototype.dayOfWeek](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfW--6fbb674a77.md)
- [Temporal.PlainDate.prototype.dayOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfY--5e3446361e.md)
