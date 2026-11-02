---
title: 'MDN — Performance: mark() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance/mark
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66116949111f3d90e5b7a65cb59aeacad789ecd3c72294d95ae47274b0dc1a89
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — Performance: mark() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md) · [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [console: timeEnd() static method](Web-API-console-timeEnd_static--80a7839e20.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance/mark) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/mark/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/mark/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Performance.mark`

## Reference text

*[worker availability: see upstream page]*

The **`mark()`** method creates a named [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) object representing a high resolution timestamp marker in the browser's performance timeline.

## Syntax

```js-nolint
mark(name)
mark(name, markOptions)
```

### Parameters

- `name`
  - : A string representing the name of the mark. Must not be the same name as one of the properties of the deprecated [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface.

- `markOptions` *[optional]*
  - : An object for specifying a timestamp and additional metadata for the mark.
    - `detail` *[optional]*
      - : Arbitrary metadata to include in the mark. Defaults to `null`. Must be [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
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

The [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) entry that was created.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError): Thrown if the `name` is one of the properties of the deprecated [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface. See the [example below](#reserved_names).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md): Thrown if `startTime` is negative.

## Examples

### Creating named markers

The following example uses `mark()` to create named [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) entries. You can create several marks with the same name. You can also assign them, to have a reference to the [PerformanceMark](Web-API-PerformanceMark--828fc97042.md) object that has been created.

```js
performance.mark("login-started");
performance.mark("login-started");
performance.mark("login-finished");
performance.mark("form-sent");

const videoMarker = performance.mark("video-loaded");
```

### Creating markers with details

The performance mark is configurable using the `markOptions` object where you can put additional information in the `detail` property, which can be of any type.

```js
performance.mark("login-started", {
  detail: "Login started using the login button in the top menu.",
});

performance.mark("login-started", {
  detail: { htmlElement: myElement.id },
});
```

### Creating markers with a different start time

The default timestamp of the `mark()` method is [performance.now()](Web-API-Performance-now--d52a9670c0.md). You can set it to a different time using the `startTime` option in `markOptions`.

```js
performance.mark("start-checkout", {
  startTime: 20.0,
});

performance.mark("login-button-pressed", {
  startTime: myEvent.timeStamp,
});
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

### Reserved names

Note in order to maintain backwards compatibility, names that are part of the deprecated [PerformanceTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceTiming) interface can't be used. The following example throws:

```js example-bad
performance.mark("navigationStart");
// SyntaxError: "navigationStart" is part of
// the PerformanceTiming interface,
// and cannot be used as a mark name
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/mark)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/mark)

## See also

- [performance.measure()](Web-API-Performance-measure--e52eee52b7.md)
- [console.timeStamp()](https://developer.mozilla.org/en-US/docs/Web/API/console/timeStamp_static)
- [console.time()](Web-API-console-time_static--de95e43e10.md)
- [console.timeEnd()](Web-API-console-timeEnd_static--80a7839e20.md)
