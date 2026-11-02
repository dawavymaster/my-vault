---
title: 'MDN — History: pushState() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/History/pushState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ea04ca779dd06558ff7b6fe44f22f0d6bd88cf267f0175dd9d0920f1519582c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 505
---

# MDN — History: pushState() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [History](Web-API-History--03b1b9a6f2.md) · [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md) · [Window: localStorage property](Web-API-Window-localStorage--1597ace4bb.md) · [Window: location property](Web-API-Window-location--ecdb89d87d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/History/pushState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/pushstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/pushstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.History.pushState`

## Reference text

The **`pushState()`** method of the [History](Web-API-History--03b1b9a6f2.md) interface adds an entry to the browser's
session history stack.

## Syntax

```js-nolint
pushState(state, unused)
pushState(state, unused, url)
```

### Parameters

- `state`
  - : The `state` object is a JavaScript object which is associated with the
    new history entry created by `pushState()`. Whenever the user navigates to
    the new `state`, a [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event is fired, and
    the `state` property of the event contains a copy of the history entry's
    `state` object.

    The `state` object can be anything that can be serialized.

    > [!NOTE]
    > Some browsers save `state` objects to the user's disk so they can be restored after the user restarts the browser, and impose a size limit on the serialized representation of a `state` object, and will throw an exception if you pass a `state` object whose serialized representation is larger than that size limit. So in cases where you want to ensure you have more space than what some browsers might impose, you're encouraged to use [sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md) and/or [localStorage](Web-API-Window-localStorage--1597ace4bb.md).

- `unused`
  - : This parameter exists for historical reasons, and cannot be omitted; passing an empty string is safe against future changes to the method.

- `url` *[optional]*
  - : The new history entry's URL. Note that the browser won't
    attempt to load this URL after a call to `pushState()`, but it may
    attempt to load the URL later, for instance, after the user restarts the browser. The
    new URL does not need to be absolute; if it's relative, it's resolved relative to the
    current URL. The new URL must be of the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) as the current
    URL; otherwise, `pushState()` will throw an exception. If this parameter
    isn't specified, it's set to the document's current URL.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated document is not fully active, or if the provided `url` parameter is not a valid URL, or if the method is called too frequently.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `state` parameter is not serializable.

## Description

In a sense, calling `pushState()` is similar to
setting `window.location = "#foo"`, in that both will also create and
activate another history entry associated with the current document.
But `pushState()` has a few advantages:

- The new URL can be any URL in the same origin as the current URL. In contrast,
  setting [window.location](Web-API-Window-location--ecdb89d87d.md) keeps you at the same document only if you
  modify only the hash.
- Changing the page's URL is optional. In contrast,
  setting `window.location = "#foo";` only creates a new history entry if the
  current hash isn't `#foo`.
- You can associate arbitrary data with your new history entry. With the hash-based
  approach, you need to encode all of the relevant data into a short string.

Note that `pushState()` never causes a [hashchange](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event) event to be
fired, even if the new URL differs from the old URL only in its hash.

## Examples

This creates a new browser history entry setting the _state_ and _url_.

### JavaScript

```js
const state = { page_id: 1, user_id: 5 };
const url = "hello-world.html";

history.pushState(state, "", url);
```

### Change a query parameter

```js
const url = new URL(location);
url.searchParams.set("foo", "bar");
history.pushState({}, "", url);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/pushState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/pushState)

## See also

- [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md)
- [Window: popstate event](Web-API-Window-popstate_event--bf56a5c094.md)
