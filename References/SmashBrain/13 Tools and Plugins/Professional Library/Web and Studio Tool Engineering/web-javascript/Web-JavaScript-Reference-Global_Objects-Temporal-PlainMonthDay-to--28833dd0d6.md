---
title: MDN — Temporal.PlainMonthDay.prototype.toString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5a3305cb1015596e56ade822233d670795eb671c3db2508660a8e57530ab33d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — Temporal.PlainMonthDay.prototype.toString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) · [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md) · [Temporal.PlainMonthDay.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--953937258f.md) · [Temporal.PlainMonthDay.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--686ea8a641.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainMonthDay.toString`

## Reference text

The **`toString()`** method of [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) instances returns a string representing this month-day in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md).

## Syntax

```js-nolint
toString()
toString(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing the following property:
    - `calendarName` *[optional]*
      - : Whether to show the calendar annotation (`[u-ca=calendar_id]`) in the return value. Possible values are:
        - `"auto"` (default)
          - : Include the calendar annotation if the calendar is not `"iso8601"`. The reference year is included if the calendar is not `"iso8601"`.
        - `"always"`
          - : Always include the calendar annotation. The reference year is always included too.
        - `"never"`
          - : Never include the calendar annotation. This makes the returned string not recoverable to the same [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) instance, although the month-day value still remains the same. The reference year is included if the calendar is not `"iso8601"`.
        - `"critical"`
          - : Always include the calendar annotation, and add a critical flag: `[!u-ca=calendar_id]`. Useful when sending the string to certain systems, but not useful for Temporal itself. The reference year is always included too.

### Return value

A string in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) representing this month-day. The calendar annotation is included as specified. The reference year is included if a calendar annotation is included or if the calendar is not `"iso8601"`.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if any of the options is invalid.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `options` is not an object or `undefined`.

## Examples

### Using toString()

```js
const md = Temporal.PlainMonthDay.from({ month: 8, day: 1 });
console.log(md.toString()); // '08-01'

const md2 = Temporal.PlainMonthDay.from({
  monthCode: "M08",
  day: 1,
  calendar: "chinese",
});
console.log(md2.toString()); // '1972-09-08[u-ca=chinese]'
```

### Using options

```js
const isoMD = Temporal.PlainMonthDay.from({ month: 8, day: 1 });
const md = Temporal.PlainMonthDay.from({
  monthCode: "M08",
  day: 1,
  calendar: "chinese",
});
console.log(isoMD.toString({ calendarName: "auto" })); // '08-01'
console.log(md.toString({ calendarName: "auto" })); // '1972-09-08[u-ca=chinese]'
console.log(isoMD.toString({ calendarName: "always" })); // '1972-08-01[u-ca=iso8601]'
console.log(md.toString({ calendarName: "always" })); // '1972-09-08[u-ca=chinese]'
console.log(isoMD.toString({ calendarName: "never" })); // '08-01'
console.log(md.toString({ calendarName: "never" })); // '1972-09-08'
console.log(isoMD.toString({ calendarName: "critical" })); // '1972-08-01[!u-ca=iso8601]'
console.log(md.toString({ calendarName: "critical" })); // '1972-09-08[!u-ca=chinese]'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/toString)

## See also

- [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
- [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)
- [Temporal.PlainMonthDay.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--953937258f.md)
- [Temporal.PlainMonthDay.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--686ea8a641.md)
