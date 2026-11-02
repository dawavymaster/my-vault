---
title: MDN — ProgressEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c0d38ba8dbf834c551c8821b801a77ab2193c811697b6cc0eddac24ee2b7da9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — ProgressEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [ProgressEvent: ProgressEvent() constructor](Web-API-ProgressEvent-ProgressEvent--4874deb422.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/progressevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/progressevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ProgressEvent`

## Reference text

*[worker availability: see upstream page]*

The **`ProgressEvent`** interface represents events that measure the progress of an underlying process, like an HTTP request (e.g., an `XMLHttpRequest`, or the loading of the underlying resource of an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) or [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent)

## Constructor

- [ProgressEvent()](Web-API-ProgressEvent-ProgressEvent--4874deb422.md)
  - : Creates a `ProgressEvent` event with the given parameters.

## Instance properties

_Also inherits properties from its parent [Event](Web-API-Event--dafe6b375e.md)_.

- [ProgressEvent.lengthComputable](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent/lengthComputable) *[read-only]*
  - : A boolean flag indicating if the ratio between the size of the data already transmitted or processed (`loaded`), and the total size of the data (`total`), is calculable.
    In other words, it tells if the progress is measurable or not.
- [ProgressEvent.loaded](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent/loaded) *[read-only]*
  - : A number indicating the size of the data already transmitted or processed.
    For a `ProgressEvent` dispatched by the browser in HTTP messages, the value refers to the size, in bytes, of the message body, excluding headers and other overhead.
    In compressed messages of unknown total size, `loaded` might refer to the size of the compressed or uncompressed data, depending on the browser.
    As of 2024, it contains the size of the compressed data in Firefox, and the uncompressed data in Chrome.
    In a `ProgressEvent` you create yourself, you can assign any numeric value to `loaded` that represents the amount of work completed relative to the `total` value.
- [ProgressEvent.total](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent/total) *[read-only]*
  - : A number indicating the total size of the data being transmitted or processed.
    For `ProgressEvent`s dispatched by the browser in HTTP messages, the value refers to the size, in bytes, of a resource and is derived from the `Content-Length` header.
    In a `ProgressEvent` you create yourself, you may wish to normalize `total` to a value such as `100` or `1` if revealing the precise number of bytes of a resource is a concern.
    If using `1` as a total, for example, then `loaded` would be a decimal value between `0` and `1`.

## Instance methods

_Inherits methods from its parent, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

### Showing the status of a request

The following example adds a `ProgressEvent` to a new [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) and uses it to display the status of the request.

```js
const progressBar = document.getElementById("p"),
  client = new XMLHttpRequest();
client.open("GET", "magical-unicorns");
client.onprogress = (pe) => {
  if (pe.lengthComputable) {
    progressBar.max = pe.total;
    progressBar.value = pe.loaded;
  }
};
client.onloadend = (pe) => {
  progressBar.value = pe.loaded;
};
client.send();
```

### Using fractions in a ProgressEvent

The total number of bytes of a resource may reveal too much information about a resource, so a number between 0 and 1 may be used in a [ProgressEvent()](Web-API-ProgressEvent-ProgressEvent--4874deb422.md) instead:

```js
function updateProgress(loaded, total) {
  const progressEvent = new ProgressEvent("progress", {
    lengthComputable: true,
    loaded,
    total,
  });

  document.dispatchEvent(progressEvent);
}

document.addEventListener("progress", (event) => {
  console.log(`Progress: ${event.loaded}/${event.total}`);
});

updateProgress(0.123456, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ProgressEvent)

## See also

- The [Event](Web-API-Event--dafe6b375e.md) base interface.
