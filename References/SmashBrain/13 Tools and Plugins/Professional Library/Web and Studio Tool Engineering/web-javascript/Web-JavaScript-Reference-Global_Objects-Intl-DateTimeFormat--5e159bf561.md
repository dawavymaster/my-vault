---
title: MDN — Intl.DateTimeFormat
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae4fb3996a6de58a0b467e60ef2058b30a46fe00bcd3b354d7ab33aa0a4e6388
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — Intl.DateTimeFormat

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.DateTimeFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) · [Intl.DateTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--e32866de0d.md) · [Intl.DateTimeFormat.prototype.formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Intl.DateTimeFormat`

## Reference text

The **`Intl.DateTimeFormat`** object enables language-sensitive date and time formatting.

[MDN InteractiveExample — JavaScript Demo: Intl.DateTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)

```js interactive-example
const date = new Date(Date.UTC(2020, 11, 20, 3, 23, 16, 738));
// Results below assume UTC timezone - your results may vary

// Specify default date formatting for language (locale)
console.log(new Intl.DateTimeFormat("en-US").format(date));
// Expected output: "12/20/2020"

// Specify default date formatting for language with a fallback language (in this case Indonesian)
console.log(new Intl.DateTimeFormat(["ban", "id"]).format(date));
// Expected output: "20/12/2020"

// Specify date and time format using "style" options (i.e. full, long, medium, short)
console.log(
  new Intl.DateTimeFormat("en-GB", {
    dateStyle: "full",
    timeStyle: "long",
    timeZone: "Australia/Sydney",
  }).format(date),
);
// Expected output: "Sunday, 20 December 2020 at 14:23:16 GMT+11"
```

## Constructor

- [Intl.DateTimeFormat()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md)
  - : Creates a new `Intl.DateTimeFormat` object.

## Static methods

- [Intl.DateTimeFormat.supportedLocalesOf()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-suppo--0c2bf04083.md)
  - : Returns an array containing those of the provided locales that are supported without having to fall back to the runtime's default locale.

## Instance properties

These properties are defined on `Intl.DateTimeFormat.prototype` and shared by all `Intl.DateTimeFormat` instances.

- [Intl.DateTimeFormat.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Intl.DateTimeFormat` instances, the initial value is the [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) constructor.
- `Intl.DateTimeFormat.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Intl.DateTimeFormat"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Intl.DateTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--e32866de0d.md)
  - : Getter function that formats a date according to the locale and formatting options of this `DateTimeFormat` object.
- [Intl.DateTimeFormat.prototype.formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md)
  - : This method receives two [Dates](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and formats the date range in the most concise way based on the locale and options provided when instantiating `DateTimeFormat`.
- [Intl.DateTimeFormat.prototype.formatRangeToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--c8769a6f5e.md)
  - : This method receives two [Dates](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and returns an Array of objects containing the locale-specific tokens representing each part of the formatted date range.
- [Intl.DateTimeFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--cfab831d2d.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects representing the date string in parts that can be used for custom locale-aware formatting.
- [Intl.DateTimeFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-resol--3ee23b3b76.md)
  - : Returns a new object with properties reflecting the locale and formatting options computed during initialization of the object.

## Examples

### Using DateTimeFormat

In basic use without specifying a locale, `DateTimeFormat` uses the default locale and default options.

```js
const date = new Date(Date.UTC(2012, 11, 20, 3, 0, 0));

// toLocaleString without arguments depends on the implementation,
// the default locale, and the default time zone
console.log(new Intl.DateTimeFormat().format(date));
// "12/19/2012" if run with en-US locale (language) and time zone America/Los_Angeles (UTC-0800)
```

### Using locales

This example shows some of the variations in localized date and time formats. In order to get the format of the language used in the user interface of your application, make sure to specify that language (and possibly some fallback languages) using the `locales` argument:

```js
const date = new Date(Date.UTC(2012, 11, 20, 3, 0, 0));

// Results below use the time zone of America/Los_Angeles (UTC-0800, Pacific Standard Time)

// US English uses month-day-year order
console.log(new Intl.DateTimeFormat("en-US").format(date));
// "12/19/2012"

// British English uses day-month-year order
console.log(new Intl.DateTimeFormat("en-GB").format(date));
// "19/12/2012"

// Korean uses year-month-day order
console.log(new Intl.DateTimeFormat("ko-KR").format(date));
// "2012. 12. 19."

// Arabic in most Arabic speaking countries uses real Arabic digits
console.log(new Intl.DateTimeFormat("ar-EG").format(date));
// "١٩‏/١٢‏/٢٠١٢"

// for Japanese, applications may want to use the Japanese calendar,
// where 2012 was the year 24 of the Heisei era
console.log(new Intl.DateTimeFormat("ja-JP-u-ca-japanese").format(date));
// "24/12/19"

// when requesting a language that may not be supported, such as
// Balinese, include a fallback language, in this case Indonesian
console.log(new Intl.DateTimeFormat(["ban", "id"]).format(date));
// "19/12/2012"
```

### Using options

The date and time formats can be customized using the `options` argument:

```js
const date = new Date(Date.UTC(2012, 11, 20, 3, 0, 0, 200));

// request a weekday along with a long date
let options = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};
console.log(new Intl.DateTimeFormat("de-DE", options).format(date));
// "Donnerstag, 20. Dezember 2012"

// an application may want to use UTC and make that visible
options.timeZone = "UTC";
options.timeZoneName = "short";
console.log(new Intl.DateTimeFormat("en-US", options).format(date));
// "Thursday, December 20, 2012, GMT"

// sometimes you want to be more precise
options = {
  hour: "numeric",
  minute: "numeric",
  second: "numeric",
  timeZone: "Australia/Sydney",
  timeZoneName: "short",
};
console.log(new Intl.DateTimeFormat("en-AU", options).format(date));
// "2:00:00 pm AEDT"

// sometimes you want to be very precise
options.fractionalSecondDigits = 3; // number digits for fraction-of-seconds
console.log(new Intl.DateTimeFormat("en-AU", options).format(date));
// "2:00:00.200 pm AEDT"

// sometimes even the US needs 24-hour time
options = {
  year: "numeric",
  month: "numeric",
  day: "numeric",
  hour: "numeric",
  minute: "numeric",
  second: "numeric",
  hour12: false,
  timeZone: "America/Los_Angeles",
};
console.log(new Intl.DateTimeFormat("en-US", options).format(date));
// "12/19/2012, 19:00:00"

// to specify options but use the browser's default locale, use undefined
console.log(new Intl.DateTimeFormat(undefined, options).format(date));
// "12/19/2012, 19:00:00"

// sometimes it's helpful to include the period of the day
options = { hour: "numeric", dayPeriod: "short" };
console.log(new Intl.DateTimeFormat("en-US", options).format(date));
// 10 at night
```

The used calendar and numbering formats can also be set independently via `options` arguments:

```js
const options = { calendar: "chinese", numberingSystem: "arab" };
const dateFormat = new Intl.DateTimeFormat(undefined, options);
const usedOptions = dateFormat.resolvedOptions();

console.log(usedOptions.calendar);
// "chinese"

console.log(usedOptions.numberingSystem);
// "arab"

console.log(usedOptions.timeZone);
// "America/New_York" (the users default timezone)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)

## See also

- [Polyfill of `Intl.DateTimeFormat` in FormatJS](https://formatjs.github.io/docs/polyfills/intl-datetimeformat/)
- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [Date.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleString)
- [Date.prototype.toLocaleDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleDateString)
- [Date.prototype.toLocaleTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleTimeString)
- [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md)
- [Temporal.PlainDate.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md)
- [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)
- [Temporal.PlainTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toLoca--c6a2486289.md)
- [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)
- [Temporal.PlainMonthDay.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--686ea8a641.md)
- [Temporal.ZonedDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--94a0082cf9.md)
