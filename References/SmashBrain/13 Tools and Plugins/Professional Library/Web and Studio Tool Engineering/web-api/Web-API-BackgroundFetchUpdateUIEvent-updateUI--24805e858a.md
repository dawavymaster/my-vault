---
title: 'MDN — BackgroundFetchUpdateUIEvent: updateUI() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent/updateUI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5d1ef6080fa6843af40b7e3d35c3e250382054bfe77f858062d5698eb3db5d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
upstream_status:
- experimental
---

# MDN — BackgroundFetchUpdateUIEvent: updateUI() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent/updateUI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchupdateuievent/updateui/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchupdateuievent/updateui/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BackgroundFetchUpdateUIEvent.updateUI`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent/updateUI)*[worker availability: see upstream page]*

The **`updateUI()`** method of the [BackgroundFetchUpdateUIEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent) interface updates the title and icon in the user interface to show the status of a background fetch.

This method may only be run once, to notify the user on a failed or a successful fetch.

## Syntax

```js-nolint
updateUI()
updateUI(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing any of the following:
    - `icons` *[optional]*
      - : A list of one or more image resources, containing icons for use in the user interface. An image resource is an object containing:
        - `src`
          - : A string which is a URL of an image.
        - `sizes` *[optional]*
          - : A string which is equivalent to the `sizes` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
        - `type` *[optional]*
          - : A string containing an image MIME type.
        - `label` *[optional]*
          - : A string providing a name for the associated image.

    - `title` *[optional]*
      - : A string containing the new title of the user interface.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any of the following are true:
    - The [isTrusted](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted) property is `false`.
    - The [BackgroundFetchUpdateUIEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent) UI updated flag is already set, indicating that the `updateUI()` method has already been called.
    - The [BackgroundFetchUpdateUIEvent](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent) is not active.

## Examples

The following example demonstrates updating the UI with a title and image icon on a successful fetch.

```js
addEventListener("backgroundfetchsuccess", (event) => {
  event.updateUI({
    title: "Episode 5 ready to listen!",
    icon: {
      src: "path/to/success.ico",
      sizes: "16x16 32x32 64x64",
    },
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent/updateUI)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchUpdateUIEvent/updateUI)
