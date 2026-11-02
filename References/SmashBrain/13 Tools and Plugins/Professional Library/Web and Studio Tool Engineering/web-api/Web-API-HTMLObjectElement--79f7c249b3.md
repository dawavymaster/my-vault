---
title: MDN — HTMLObjectElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 211a1aac7015c0ca6e450d623d4b9d0475e47cec42c0489fb2f6aaec670d5be4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 634
---

# MDN — HTMLObjectElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [`<map>` HTML image map element](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md) · [`<object>` HTML external object element](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlobjectelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlobjectelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLObjectElement`

## Reference text

The **`HTMLObjectElement`** interface provides special properties and methods (beyond those on the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element, representing external resources.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLObjectElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/align) *[deprecated]*
  - : A string representing an enumerated property indicating alignment of the element's contents with respect to the surrounding context. The possible values are `"left"`, `"right"`, `"justify"`, and `"center"`.
- [HTMLObjectElement.archive](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/archive) *[deprecated]*
  - : A string that reflects the [`archive`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, containing a list of archives for resources for this object.
- [HTMLObjectElement.border](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/border) *[deprecated]*
  - : A string that reflects the [`border`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the width of a border around the object.
- [HTMLObjectElement.code](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/code) *[deprecated]*
  - : A string representing the name of an applet class file, containing either the applet's subclass, or the path to get to the class, including the class file itself.
- [HTMLObjectElement.codeBase](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/codeBase) *[deprecated]*
  - : A string that reflects the [`codebase`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the base path to use to resolve relative URIs.
- [HTMLObjectElement.codeType](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/codeType) *[deprecated]*
  - : A string that reflects the [`codetype`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the content type of the data.
- [HTMLObjectElement.contentDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/contentDocument) *[read-only]*
  - : Returns a [Document](Web-API-Document--50ea3a2869.md) representing the active document of the object element's nested browsing context, if any; otherwise `null`.
- [HTMLObjectElement.contentWindow](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/contentWindow) *[read-only]*
  - : Returns a [WindowProxy](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy) representing the window proxy of the object element's nested browsing context, if any; otherwise `null`.
- [HTMLObjectElement.data](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/data)
  - : Returns a string that reflects the [`data`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the address of a resource's data.
- [HTMLObjectElement.declare](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/declare) *[deprecated]*
  - : A boolean value that reflects the [`declare`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, indicating that this is a declaration, not an instantiation, of the object.
- [HTMLObjectElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/form) *[read-only]*
  - : Returns a [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) representing the object element's form owner, or null if there isn't one.
- [HTMLObjectElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/height)
  - : Returns a string that reflects the [`height`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the displayed height of the resource in CSS pixels.
- [HTMLObjectElement.hspace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/hspace) *[deprecated]*
  - : A `long` representing the horizontal space in pixels around the control.
- [HTMLObjectElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/name)
  - : Returns a string that reflects the [`name`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the name of the browsing context.
- [HTMLObjectElement.standby](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/standby) *[deprecated]*
  - : A string that reflects the [`standby`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying a message to display while the object loads.
- [HTMLObjectElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/type)
  - : A string that reflects the [`type`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the MIME type of the resource.
- [HTMLObjectElement.useMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/useMap) *[deprecated]*
  - : A string that reflects the [`usemap`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying a [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md) element to use.
- [HTMLObjectElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/validationMessage) *[read-only]*
  - : Returns a string representing a localized message that describes the validation constraints that the control does not satisfy (if any). This is the empty string if the control is not a candidate for constraint validation (`willValidate` is `false`), or it satisfies its constraints.
- [HTMLObjectElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/validity) *[read-only]*
  - : Returns a [ValidityState](Web-API-ValidityState--8e18cc259e.md) with the validity states that this element is in.
- [HTMLObjectElement.vspace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/vspace) *[deprecated]*
  - : A `long` representing the horizontal space in pixels around the control.
- [HTMLObjectElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/width)
  - : A string that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) HTML attribute, specifying the displayed width of the resource in CSS pixels.
- [HTMLObjectElement.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/willValidate) *[read-only]*
  - : Returns a boolean value that indicates whether the element is a candidate for constraint validation. Always `false` for `HTMLObjectElement` objects.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLObjectElement.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/checkValidity)
  - : Always returns `true` because [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) elements are never candidates for constraint validation.
- [HTMLObjectElement.getSVGDocument()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/getSVGDocument)
  - : Returns the embedded SVG as a [Document](Web-API-Document--50ea3a2869.md).
- [HTMLObjectElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/reportValidity)
  - : Always returns `true` because [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) elements are never candidates for constraint validation.
- [HTMLObjectElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/setCustomValidity)
  - : Sets a custom validity message for the element. If this message is not the empty string, then the element is suffering from a custom validity error, and does not validate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement)

## See also

- The HTML element implementing this interface: [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md)
