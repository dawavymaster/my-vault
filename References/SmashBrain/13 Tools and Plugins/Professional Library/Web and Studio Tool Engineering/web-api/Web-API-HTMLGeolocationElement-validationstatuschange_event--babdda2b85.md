---
title: 'MDN — HTMLGeolocationElement: validationstatuschange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/validationstatuschange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 393afeec9c97bb16d2f8f5f1598d95555e47257ecfacc562e6ecada3533f3214
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: validationstatuschange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: invalidReason property](Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) · [`<geolocation>` HTML geolocation element](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/validationstatuschange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/validationstatuschange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/validationstatuschange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLGeolocationElement.validationstatuschange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/validationstatuschange_event)

The **`validationstatuschange`** event of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface is fired whenever the [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element's [isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) value changes.

This occurs as a result of a [blocker](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) being added to or removed from a `<geolocation>` element.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("validationstatuschange", (event) => { })

onvalidationstatuschange = (event) => { }
```

## Event type

An [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Using `validationstatuschange` to report invalid reasons

In our [Exploring invalid reasons demo](https://mdn.github.io/dom-examples/geolocation-element/exploring-invalid-reasons/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/exploring-invalid-reasons)), we use a `validationstatuschange` event handler to report when a `<geolocation>` element becomes valid, and report the invalid reason when it becomes invalid:

```js
geo.addEventListener("validationstatuschange", () => {
  if (geo.isValid) {
    reasonElem.textContent = `<geolocation> is valid`;
  } else {
    reasonElem.textContent = `Invalid reason: ${geo.invalidReason}`;
  }
});
```

Whenever the validation status changes, we check whether the `<geolocation>` element is valid using [HTMLGeolocationElement.isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid), and if so, print a message confirming this to the `<p>` element text content. If the `<geolocation>` element is invalid, we print the [HTMLGeolocationElement.invalidReason](Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) to the `<p>` element text content.

See the [HTMLGeolocationElement.invalidReason](Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) page for a full walkthrough of this example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/validationstatuschange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/validationstatuschange_event)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element
