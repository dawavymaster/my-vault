---
title: MDN — `data-*` HTML global attributes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/data-*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd1afde32ded8ddd94d770e3b2cbb46804ec768a5147419f95cf11abf6139c40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 418
---

# MDN — `data-*` HTML global attributes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: dataset property](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md) · [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Use data attributes](Web-HTML-How_to-Use_data_attributes--03342fb2f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/data-*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/data-_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/data-_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.data_attributes`

## Reference text

The **`data-*`** [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) form a class of attributes called **custom data attributes**, that allow proprietary information to be exchanged between the [HTML](Web-HTML--861c0fcac6.md) and its [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) representation by scripts.

[MDN InteractiveExample — HTML Demo: data-*](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/data-*)

```html interactive-example
<h1>Secret agents</h1>

<ul>
  <li data-id="10784">Jason Walters, 003: Found dead in "A View to a Kill".</li>
  <li data-id="97865">
    Alex Trevelyan, 006: Agent turned terrorist leader; James' nemesis in
    "Goldeneye".
  </li>
  <li data-id="45732">
    James Bond, 007: The main man; shaken but not stirred.
  </li>
</ul>
```

```css interactive-example
h1 {
  margin: 0;
}

ul {
  margin: 10px 0 0;
}

li {
  position: relative;
  width: 200px;
  padding-bottom: 10px;
}

li::after {
  content: "Data ID: " attr(data-id);
  position: absolute;
  top: -22px;
  left: 10px;
  background: black;
  color: white;
  padding: 2px;
  border: 1px solid #eeeeee;
  opacity: 0;
  transition: 0.5s opacity;
}

li:hover::after {
  opacity: 1;
}
```

All such custom data are available via the [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) interface of the element the attribute is set on. The [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md) property gives access to them.
The `*` may be replaced by any name following [the production rule of XML names](https://www.w3.org/TR/xml/#NT-Name) which includes the following recommendations:

- The name should not start with `xml` (case-insensitive), as it's reserved for future XML specifications.
- The name should not contain any colon characters (`:`), as XML assigns meaning to such names.
- The name should not contain any capital letters, as XML is all lowercase.

These are recommendations. If these naming recommendations are not followed, no errors will occur. The attributes will still be matched using CSS [attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md), with the attribute being case insensitive and any attribute value being case-sensitive. Attributes not conforming to these three recommendations will also still be recognized by the JavaScript [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md) property and user-agents will include the attribute in the [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap) containing all the custom data attributes for an [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md).

If you plan to use [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md), the portion of the attribute name following the `data-` can only include characters allowed in JavaScript property names (and hyphens, which will be removed). The `dataset` version of the attribute name removes the "data-" prefix and converts the rest of the name from [kebab-case](https://developer.mozilla.org/en-US/docs/Glossary/kebab_case) to camelCase. For example, `element.getAttribute("data-test")` is equivalent to `element.dataset.test` and `data-test-abc` will be accessible as `HTMLElement.dataset.testAbc` (or by `HTMLElement.dataset["testAbc"]`). Avoid non-alphabetic characters following a hyphen, such as `data-test-1` or `data--test`, as they will not be recognized by [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md).

## Usage notes

By adding `data-*` attributes, even ordinary HTML elements can become rather complex and powerful program-objects. For example, a space-ship "[sprite](https://en.wikipedia.org/wiki/Sprite_(computer_graphics))_"_ in a game could just be an [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element with a [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute and several `data-*` attributes:

```html
<img
  class="spaceship cruiserX3"
  src="shipX3.png"
  data-ship-id="324"
  data-weapons="laserI laserII"
  data-shields="72%"
  data-x="414354"
  data-y="85160"
  data-z="31940" />
```

```js
function clickSpaceship() {
  spaceships[this.dataset.shipId].blasted();
}

document.querySelectorAll("img.spaceship").forEach((ship) => {
  ship.addEventListener("click", clickSpaceship);
});
```

For a more in-depth tutorial about using HTML data attributes, see [Using data attributes](Web-HTML-How_to-Use_data_attributes--03342fb2f0.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/data-*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/data-*)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- The [HTMLElement.dataset](../web-api/Web-API-HTMLElement-dataset--6e32cb62fe.md) property that allows you to access and modify these values.
- [Using data attributes](Web-HTML-How_to-Use_data_attributes--03342fb2f0.md)
