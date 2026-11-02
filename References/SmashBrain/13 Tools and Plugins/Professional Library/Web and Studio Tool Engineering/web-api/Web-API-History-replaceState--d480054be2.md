---
title: 'MDN — History: replaceState() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05a085e2172b2e620e1be36e88c2ac0f8269731086ebbe6f8a0ae24dda47aa4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 289
---

# MDN — History: replaceState() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [History](Web-API-History--03b1b9a6f2.md) · [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/replacestate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/history/replacestate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.History.replaceState`

## Reference text

The **`replaceState()`** method of the [History](Web-API-History--03b1b9a6f2.md) interface modifies the current
history entry, replacing it with the state object and
URL passed in the method parameters. This method is particularly useful
when you want to update the state object or URL of the current history entry in response
to some user action.

## Syntax

```js-nolint
replaceState(state, unused)
replaceState(state, unused, url)
```

### Parameters

- `state`
  - : An object which is associated with the history entry
    passed to the `replaceState()` method. The state object can be
    `null`.
- `unused`
  - : This parameter exists for historical reasons, and cannot be omitted; passing the empty string is traditional, and safe against future changes to the method.
- `url` *[optional]*
  - : The URL of the history entry. The new URL must be of the same origin as the current
    URL; otherwise the `replaceState()` method throws an exception.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated document is not fully active, or if the provided `url` parameter is not a valid URL, or if the method is called too frequently.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `state` parameter is not serializable.

## Examples

Suppose `https://www.mozilla.org/foo.html` executes the following JavaScript:

```js
const stateObj = { foo: "bar" };
history.pushState(stateObj, "", "bar.html");
```

On the next page you could then use `history.state` to access the `stateObj` that was just added.

The explanation of these two lines above can be found in the [Working with the History API](Web-API-History_API-Working_with_the_History_API--25f06faa25.md) article. Then suppose
`https://www.mozilla.org/bar.html` executes the following
JavaScript:

```js
history.replaceState(stateObj, "", "bar2.html");
```

This will cause the URL bar to display
`https://www.mozilla.org/bar2.html`, but won't cause the browser
to load `bar2.html` or even check that `bar2.html` exists.

Suppose now that the user navigates to
`https://www.microsoft.com`, then clicks the Back button. At this
point, the URL bar will display `https://www.mozilla.org/bar2.html`.
If the user now clicks Back again, the URL bar will
display `https://www.mozilla.org/foo.html`, and totally bypass bar.html.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState)
