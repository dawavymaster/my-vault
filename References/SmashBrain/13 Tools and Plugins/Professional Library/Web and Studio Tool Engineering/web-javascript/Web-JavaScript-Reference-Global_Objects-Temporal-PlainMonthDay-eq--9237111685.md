---
title: MDN — Temporal.PlainMonthDay.prototype.equals()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/equals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c685a3e7d7ee06c76f4a73a5c79e5c5e4c4ab0929094316f5dd6efef6c19f53
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Temporal.PlainMonthDay.prototype.equals()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) · [Temporal.PlainMonthDay() constructor](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-Pl--3f28a34c9f.md) · [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/equals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/equals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/equals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainMonthDay.equals`

## Reference text

The **`equals()`** method of [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) instances returns `true` if this month-day is equivalent in value to another month-day (in a form convertible by [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)), and `false` otherwise. They are compared both by their underlying ISO date values and their calendars.

> [!NOTE]
> `PlainMonthDay` objects keep track of a reference ISO year, which is also used in the comparison. This year is automatically set when using the [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md) method, but can be set manually using the [Temporal.PlainMonthDay()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-Pl--3f28a34c9f.md) constructor, causing two equivalent month-days to be considered different if they have different reference years. For this reason, you should avoid using the constructor directly and prefer the `from()` method.

## Syntax

```js-nolint
equals(other)
```

### Parameters

- `other`
  - : A string, an object, or a [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) instance representing the other month-day to compare. It is converted to a `Temporal.PlainMonthDay` object using the same algorithm as [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md).

### Return value

`true` if this month-day is equal to `other` both in their date value and their calendar, `false` otherwise.

## Examples

### Using equals()

```js
const md1 = Temporal.PlainMonthDay.from("2021-08-01");
const md2 = Temporal.PlainMonthDay.from({ year: 2020, month: 8, day: 1 }); // Year doesn't matter
console.log(md1.equals(md2)); // true

const md3 = Temporal.PlainMonthDay.from("2021-08-01[u-ca=japanese]");
console.log(md1.equals(md3)); // false

const md4 = Temporal.PlainMonthDay.from("2021-08-02");
console.log(md1.equals(md4)); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/equals)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/equals)

## See also

- [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
