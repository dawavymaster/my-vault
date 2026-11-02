---
title: 'MDN — ElementInternals: setFormValue() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setFormValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ffaf4637f0e494d4ee1606aa6115f6ff508f71511fee43cf0cc2b3ab5616eab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — ElementInternals: setFormValue() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [File](Web-API-File--8e419181af.md) · [FormData](Web-API-FormData--8065b9d797.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setFormValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/setformvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/setformvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ElementInternals.setFormValue`

## Reference text

The **`setFormValue()`** method of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface sets the element's submission value and state, communicating these to the user agent.

## Syntax

```js-nolint
setFormValue(value)
setFormValue(value, state)
```

### Parameters

- `value`
  - : A [File](Web-API-File--8e419181af.md), a string, or a [FormData](Web-API-FormData--8065b9d797.md) as the value to be submitted to the server.
- `state` *[optional]*
  - : A [File](Web-API-File--8e419181af.md), a string, or a [FormData](Web-API-FormData--8065b9d797.md) representing the input made by the user.
    This allows the application to re-display the information that the user submitted, in the form that they submitted it, if required.

> [!NOTE]
> In general, `state` is used to pass information specified by a user, the `value` is suitable for submission to a server, post sanitization.
> For example, if a custom element asked a user to submit a date, the user might enter "3/15/2019".
> This would be the `state`.
> The server expects a date format of `2019-03-15`, the date in this format would be passed as the `value`.

### Return value

Undefined.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element does not have its `formAssociated` property set to `true`.

## Examples

In the following example, a checkbox custom element sets `on` as the value to send to the server, and `checked` as the state.

```js
this.internals_.setFormValue("on", "checked");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setFormValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setFormValue)
