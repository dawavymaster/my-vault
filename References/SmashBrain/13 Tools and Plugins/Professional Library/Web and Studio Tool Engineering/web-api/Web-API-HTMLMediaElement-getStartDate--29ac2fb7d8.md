---
title: 'MDN — HTMLMediaElement: getStartDate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/getStartDate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03add285d3a0432a30e6cf5667fbf726487854fc217b8ae9fd5666a725dcbd8a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 449
---

# MDN — HTMLMediaElement: getStartDate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: currentTime property](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) · [HTMLMediaElement: loadeddata event](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md) · [HTMLMediaElement: readyState property](Web-API-HTMLMediaElement-readyState--7d8b248341.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/getStartDate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/getstartdate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/getstartdate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.getStartDate`

## Reference text

The **`getStartDate()`** method of the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface returns a new [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object representing the real-world date and time corresponding to the beginning of the media.

This is useful for media streams that are anchored to a real-world clock, such as a live broadcast that began at a specific date and time. For media that does not include date and time information, the returned `Date` object will have a time value of [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

## Syntax

```js-nolint
getStartDate()
```

### Parameters

None.

### Return value

A [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object representing the start date and time of the media. If the media does not include date and time information, the returned `Date` object will have a time value of `NaN`.

## Description

Internally, each media element tracks a start date, which begins as `NaN` (not set). Once the browser has loaded enough data to read the media's metadata, it sets the start date to the real-world time that corresponds to the beginning of the media — if the format provides one. If it doesn't, the start date stays `NaN`.

For media that does specify a start time and date (for example, a live TV broadcast streamed over the web), `getStartDate()` returns a `Date` object corresponding to the real-world time at which the media begins. This allows media player controls to display absolute times (such as "2:30 PM") rather than times relative to the start of playback (such as "3 hours, 12 minutes").

The returned `Date` will have a time value of `NaN` (making it an [invalid date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)) in either of the following cases:

- No data has been loaded yet ([readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) is `HAVE_NOTHING`), so the start date hasn't been set.
- The media format doesn't include date and time information.

The start date is not guaranteed to be available as soon as the [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event) event fires. For example, [HLS](https://developer.apple.com/documentation/http-live-streaming) streams carry dates in segment-level `#EXT-X-PROGRAM-DATE-TIME` tags, which may not have been read yet at that point. Listening for the [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md) event instead is more reliable across formats, because by then the browser has loaded enough data to determine the start date.

## Examples

### Displaying the start date of a live stream

This example retrieves the start date of a live stream — the real-world date and time at which the broadcast began, as embedded in the stream by the server — and displays it. It listens for the [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md) event, which fires once enough data has been loaded for the start date to be available.

#### HTML

```html
<video src="livestream.m3u8" controls></video>
<output>Start date: loading…</output>
```

#### JavaScript

```js
const video = document.querySelector("video");
const display = document.querySelector("output");

video.addEventListener("loadeddata", () => {
  const startDate = video.getStartDate();

  if (isNaN(startDate.getTime())) {
    display.textContent = "Start date: not available";
  } else {
    display.textContent = `Start date: ${startDate.toLocaleString()}`;
  }
});
```

#### Result

The output below shows the start date of the media, as provided by the server.
Note that this is encoded in the example metadata in [stream.m3u8](https://github.com/mdn/dom-examples/blob/main/media/getstartdate/stream.m3u8).

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/getStartDate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/getStartDate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/getStartDate)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)
- [HTMLMediaElement.currentTime](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md)
- [HTMLMediaElement.duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration)
