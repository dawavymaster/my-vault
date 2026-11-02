---
title: 'MDN — Location: assign() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Location/assign
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2031bb40b38c81f1c74d6b853c35c6444efe139173c21090b2a9e50aa5c74ec8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Location: assign() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Location](Web-API-Location--bc5c94c778.md) · [URL](Web-API-URL--0c7990c7b3.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Location/assign) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/assign/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/assign/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Location.assign`

## Reference text

The **`assign()`** method of the [Location](Web-API-Location--bc5c94c778.md)
interface causes the window to load
and display the document at the URL specified. After the navigation occurs, the user can
navigate back to the page that called `Location.assign()` by pressing the "back" button.

## Syntax

```js-nolint
assign(url)
```

### Parameters

- `url`
  - : A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier), such as a [URL](Web-API-URL--0c7990c7b3.md) object, containing the URL of the page to navigate to; for example, an absolute URL such as `https://developer.mozilla.org/en-US/docs/Web/API/Location/reload`, or a relative URL — such as `/Web` (just a path, for navigating to another document at the same origin) or `#specifications` (just a fragment string, for navigating to some part of the same page), and so on.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) of the script calling the method is not the [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy) of the page originally described by the [Location](Web-API-Location--bc5c94c778.md) object, mostly when the script is hosted on a different domain. Browsers also throttle navigations and may throw this error, generate a warning, or ignore the call if it's called too frequently.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `url` parameter is not a valid URL.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
// Navigate to the Location.reload article
window.location.assign(
  "https://developer.mozilla.org/en-US/docs/Web/API/Location/reload",
);

// Then navigate to its Specifications section
window.location.assign("#specifications");

// Eventually navigate to https://developer.mozilla.org/en-US/docs/Web
window.location.assign("/Web");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location/assign)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location/assign)

## See also

- The [Location](Web-API-Location--bc5c94c778.md) interface it belongs to.
- Similar methods: [Location.replace()](https://developer.mozilla.org/en-US/docs/Web/API/Location/replace) and
  [Location.reload()](https://developer.mozilla.org/en-US/docs/Web/API/Location/reload).
