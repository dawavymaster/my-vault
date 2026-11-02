---
title: 'MDN — HTMLLabelElement: htmlFor property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/htmlFor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ebb97b38953fdd6ee336e2225840d9e599cab80c85753e520989635b128d6ae9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — HTMLLabelElement: htmlFor property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [`<label>` HTML label element](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/htmlFor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllabelelement/htmlfor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllabelelement/htmlfor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLLabelElement.htmlFor`

## Reference text

The **`htmlFor`** property of the [HTMLLabelElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement) interface is the ID of the associated label's control element. It reflects the value of, and is used to set and get the [`for`](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) content attribute.

## Value

A string that contains the ID of the element associated with the control.

## Description

An `HTMLLabelElement` should be associated with a control element so that clicking on the label activates the control. The `for` attribute, reflected in the `htmlFor` property, should contain the `id` of the associated control element.

> [!NOTE]
> If this property has a value, the [HTMLLabelElement.control](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/control) property must refer to the same control.

The `htmlFor` attribute provides JavaScript access to the `for` attribute value. `htmlFor` is used instead of `for` to avoid clashing with the JavaScript `for` reserved word ([this is no longer strictly necessary, so may change in the future](https://github.com/whatwg/html/issues/9379)).

## Example

### Basic usage

In this example, the `<label>` element's `for` attribute value is `username`, which is linked to the `<input>` via its `id` attribute. We use the `htmlFor` DOM property to access the `for` attribute value.

```html
<label for="username">Enter your username:</label>
<input id="username" name="username" type="text" />
```

```js
document.querySelector("label").htmlFor;
// username
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/htmlFor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/htmlFor)

## See also

- [HTMLLabelElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement)
- [HTMLLabelElement.control](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLabelElement/control)
- [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)
- [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [HTML forms guide](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
