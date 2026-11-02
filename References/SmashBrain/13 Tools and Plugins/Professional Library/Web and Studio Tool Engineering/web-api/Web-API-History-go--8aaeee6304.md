---
title: 'MDN — History: go() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/History/go
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c649d1c9b9153e5ccb7df72f360de544ee7fdef714636bb23345826812600bbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — History: go() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [History](Web-API-History--03b1b9a6f2.md) · [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md) · [Window: popstate event](Web-API-Window-popstate_event--bf56a5c094.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/History/go) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/go/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/go/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.History.go`

## Reference text

The **`go()`** method of the [History](Web-API-History--03b1b9a6f2.md) interface loads a specific page from the
session history. You can use it to move forwards and backwards through the history
depending on the value of a parameter.

This method is [asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md). Add a listener for the
[popstate](Web-API-Window-popstate_event--bf56a5c094.md) event in order to determine when the navigation has completed.

## Syntax

```js-nolint
go()
go(delta)
```

### Parameters

- `delta` *[optional]*
  - : The position in the history to which you want to move, relative to the current page.
    A negative value moves backwards, a positive value moves forwards. So, for example,
    `history.go(2)` moves forward two pages and `history.go(-2)`
    moves back two pages. If no value is passed or if `delta` equals 0, it has
    the same result as calling `location.reload()`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated document is not fully active. Browsers also throttle navigations and may throw this error, generate a warning, or ignore the call if it's called too frequently.

## Examples

To move back one page (the equivalent of calling [back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back)):

```js
history.go(-1);
```

To move forward a page, just like calling [forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward):

```js
history.go(1);
```

To move forward two pages:

```js
history.go(2);
```

To move backwards by two pages:

```js
history.go(-2);
```

And finally, either of the following statements will reload the current page:

```js
history.go();
history.go(0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/go)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/go)

## See also

- [History](Web-API-History--03b1b9a6f2.md)
- [back()](https://developer.mozilla.org/en-US/docs/Web/API/History/back)
- [forward()](https://developer.mozilla.org/en-US/docs/Web/API/History/forward)
- [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event
- [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md)
