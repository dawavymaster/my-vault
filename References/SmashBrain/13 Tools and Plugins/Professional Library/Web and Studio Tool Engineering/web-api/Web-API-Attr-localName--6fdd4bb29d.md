---
title: 'MDN — Attr: localName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Attr/localName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5663919f190985df36158cc26cdad89b9df36b5d4774e4c9983461c705cdd842
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — Attr: localName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Element](Web-API-Element--269bf6482f.md) · [`<label>` HTML label element](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) · [<svg>](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Attr/localName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/localname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/localname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Attr.localName`

## Reference text

The read-only **`localName`** property of the [Attr](Web-API-Attr--cccf5b5864.md) interface returns the _local part_ of the _qualified name_ of an attribute, that is the name of the attribute, stripped from any namespace in front of it. For example, if the qualified name is `xml:lang`, the returned local name is `lang`, if the element supports that namespace.

The local name is always in lower case, whatever case at the attribute creation.

> [!NOTE]
> HTML only supports a fixed set of namespaces on SVG and MathML elements. These are `xml` (for the `xml:lang` attribute), `xlink` (for the `xlink:href`, `xlink:show`, `xlink:target` and `xlink:title` attributes) and `xpath`.
>
> That means that the local name of an attribute of an HTML element is always be equal to its qualified name: Colons are treated as regular characters. In XML, like in SVG or MathML, the colon denotes the end of the prefix and what is before is the namespace; the local name may be different from the qualified name.

## Value

A string representing the local part of the attribute's qualified name.

## Example

The following example displays the local name of the first attribute of the two first elements, when we click on the appropriate button. The [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element is XML and supports namespaces leading to the local name (`lang`) to be different from the qualified name `xml:lang`. The [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element is HTML, that doesn't support namespaces, leading to a local name and the qualified name to be both `xml:lang`.

### HTML

```html
<svg xml:lang="en-US" class="struct" height="1" width="1">Click me</svg>
<label xml:lang="en-US" class="struct"></label>

<p>
  <button>Show value for &lt;svg&gt;</button>
  <button>Show value for &lt;label&gt;</button>
</p>

<p>
  Local part of the attribute <code>xml:lang</code>:
  <output id="result">None.</output>
</p>
```

### JavaScript

```js
const elements = document.querySelectorAll(".struct");
const buttons = document.querySelectorAll("button");
const outputEl = document.querySelector("#result");

let i = 0;
for (const button of buttons) {
  const element = elements[i];
  button.addEventListener("click", () => {
    const attribute = element.attributes[0];
    outputEl.value = attribute.localName;
  });
  i++;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/localName)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/localName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr/localName)

## See also

- The properties [Attr.name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name), returning the qualified name of the attribute, and [Attr.prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix), the namespace prefix.
- The [Element.localName()](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName) property, returning the local name of an [Element](Web-API-Element--269bf6482f.md).
