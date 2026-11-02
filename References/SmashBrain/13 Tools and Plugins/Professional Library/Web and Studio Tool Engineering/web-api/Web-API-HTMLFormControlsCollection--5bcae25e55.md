---
title: MDN — HTMLFormControlsCollection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5933a7490528c276d9e241ba8da42b3296599b46688f42835b0bd9d3a4d98060
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — HTMLFormControlsCollection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLFormControlsCollection: namedItem() method](Web-API-HTMLFormControlsCollection-namedItem--68819df204.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLFormElement: elements property](Web-API-HTMLFormElement-elements--332b002d7b.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformcontrolscollection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformcontrolscollection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLFormControlsCollection`

## Reference text

The **`HTMLFormControlsCollection`** interface represents a _collection_ of HTML _form control elements_, returned by the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface's [elements](Web-API-HTMLFormElement-elements--332b002d7b.md) property.

The collection returned by [HTMLFormElement.elements](Web-API-HTMLFormElement-elements--332b002d7b.md) includes the form's associated listed form controls. See [HTMLFormElement.elements](Web-API-HTMLFormElement-elements--332b002d7b.md) for the list of [listed form controls](Web-API-HTMLFormElement-elements--332b002d7b.md) and an explanation of [form association](Web-API-HTMLFormElement-elements--332b002d7b.md).

This interface replaces one method from [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md), on which it is based.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection)

## Instance properties

_This interface inherits the properties of its parent, [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)._

## Instance methods

_This interface inherits the methods of its parent, [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)._

- [HTMLFormControlsCollection.namedItem()](Web-API-HTMLFormControlsCollection-namedItem--68819df204.md)
  - : Returns the [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList) or the [Element](Web-API-Element--269bf6482f.md) in the collection whose `name` or `id` matches the specified name, or `null` if no nodes match. Note that this version of `namedItem()` hides the one inherited from [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md). Like that method, using the JavaScript array bracket syntax with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), as in `collection["value"]`, is equivalent to `collection.namedItem("value")`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormControlsCollection)

## See also

- [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md), [RadioNodeList](https://developer.mozilla.org/en-US/docs/Web/API/RadioNodeList), [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection)
