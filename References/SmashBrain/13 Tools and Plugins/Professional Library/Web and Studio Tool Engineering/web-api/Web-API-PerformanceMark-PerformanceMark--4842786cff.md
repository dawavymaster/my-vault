---
title: 'MDN — PerformanceMark: PerformanceMark() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark/PerformanceMark
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61c0544f630042f9c3367357beb67768ff9be8a7e7f2155bc78db32370a6bef5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — PerformanceMark: PerformanceMark() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance](Web-API-Performance--756d1d4876.md) · [Performance: getEntries() method](Web-API-Performance-getEntries--2d7171829b.md) · [Performance: getEntriesByName() method](Web-API-Performance-getEntriesByName--44847edc35.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark/PerformanceMark) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemark/performancemark/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancemark/performancemark/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PerformanceMark.PerformanceMark`

## Reference text

*[worker availability: see upstream page]*

The **`PerformanceMark()`** constructor creates a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) with the given name.

Unlike [performance.mark()](Web-API-Performance-mark--6bdae5f863.md), performance marks created by the constructor aren't added to the browser's performance timeline. This means that calls to the [Performance](Web-API-Performance--756d1d4876.md) interface's `getEntries*()` methods ([getEntries()](Web-API-Performance-getEntries--2d7171829b.md), [getEntriesByName()](Web-API-Performance-getEntriesByName--44847edc35.md) or [getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md)) won't show entries for these marks.

## Syntax

```js-nolint
new PerformanceMark(name)
new PerformanceMark(name, markOptions)
```

### Parameters

- `name`
  - : A string representing the name of the mark.
- `markOptions` *[optional]*
  - : An object for specifying a timestamp and additional metadata for the mark.
    - `detail` *[optional]*
      - : Arbitrary metadata to include in the mark. Defaults to `null`.
        - `devtools` *[optional]* *[experimental]*
          - : Some browsers have use a structured `devtools` object within the `detail` object as part of an Extensibility API that surfaces these in custom tracks in performance traces. See the [Chrome's Extensibility API documentation](https://developer.chrome.com/docs/devtools/performance/extension#inject_your_data_with_the_user_timings_api) for more information.
            - `dataType` *[experimental]*
              - : A string which must be set to `marker`. Identifies as a marker.
            - `color` *[optional]* *[experimental]*
              - : Defaults to `"primary"`. Must be one of `"primary"`, `"primary-light"`, `"primary-dark"`, `"secondary"`, `"secondary-light"`, `"secondary-dark"`, `"tertiary"`, `"tertiary-light"`, `"tertiary-dark"`, `"error"`.
            - `properties` *[optional]* *[experimental]*
              - : Array of key-value pairs. Values can be any JSON-compatible type.
            - `tooltipText` *[optional]* *[experimental]*
              - : Short description for tooltip.
    - `startTime` *[optional]*
      - : [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) to use as the mark time. Defaults to [performance.now()](Web-API-Performance-now--d52a9670c0.md).

### Return value

A [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) object.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError): Thrown if the `name` given to this method already exists in the [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md): Thrown if `startTime` is negative.

## Examples

### Creating named markers

The following example shows how [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) entries are constructed and then aren't part of the browser's performance timeline.

```js
new PerformanceMark("squirrel");
new PerformanceMark("monkey");
new PerformanceMark("dog");

const allEntries = performance.getEntriesByType("mark");
console.log(allEntries.length);
// 0
```

### DevTools Extensibility API

For browsers that support the [Extensibility API](https://developer.chrome.com/docs/devtools/performance/extension) you can use the `detail` parameter to provide more details in a `devtools` object that will be used to display this in performance profiles:

```js
// Marker indicating when the processed image was uploaded
performance.mark("Image Upload", {
  detail: {
    devtools: {
      dataType: "marker",
      color: "secondary",
      properties: [
        ["Image Size", "2.5MB"],
        ["Upload Destination", "Cloud Storage"],
      ],
      tooltipText: "Processed image uploaded",
    },
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark/PerformanceMark)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceMark/PerformanceMark)

## See also

- [performance.mark()](Web-API-Performance-mark--6bdae5f863.md)
