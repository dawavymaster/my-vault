---
title: MDN — HighlightRegistry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa45aa751bee6e665c23ab307125c3bd02643f98ec60a5d7b5b34cc06c2b8bc7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 292
---

# MDN — HighlightRegistry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [Highlight](Web-API-Highlight--e905df009d.md) · [HighlightRegistry: highlightsFromPoint() method](Web-API-HighlightRegistry-highlightsFromPoint--3c60609ed3.md) · [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlightregistry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlightregistry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HighlightRegistry`

## Reference text

The **`HighlightRegistry`** interface of the [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) is used to register [Highlight](Web-API-Highlight--e905df009d.md) objects to be styled using the API.
It is accessed via [CSS.highlights](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights_static).

A `HighlightRegistry` instance is a [`Map`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is the name string for a custom highlight, and the corresponding value is the associated [Highlight](Web-API-Highlight--e905df009d.md) object.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry)

## Instance properties

_The `HighlightRegistry` interface doesn't inherit any properties._

- [HighlightRegistry.size](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/size) *[read-only]*
  - : Returns the number of `Highlight` objects currently registered.

## Instance methods

_The `HighlightRegistry` interface doesn't inherit any methods_.

- [HighlightRegistry.clear()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/clear)
  - : Remove all `Highlight` objects from the registry.
- [HighlightRegistry.delete()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/delete)
  - : Remove the named `Highlight` object from the registry.
- [HighlightRegistry.entries()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/entries)
  - : Returns a new iterator object that contains each `Highlight` object in the registry, in insertion order.
- [HighlightRegistry.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/forEach)
  - : Calls the given callback once for each `Highlight` object in the registry, in insertion order.
- [HighlightRegistry.get()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/get)
  - : Gets the named `Highlight` object from the registry.
- [HighlightRegistry.has()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/has)
  - : Returns a boolean asserting whether a `Highlight` object is present the registry or not.
- [HighlightRegistry.highlightsFromPoint()](Web-API-HighlightRegistry-highlightsFromPoint--3c60609ed3.md)
  - : Returns an array of objects representing the custom highlights applied at a specific point within the viewport.
- [HighlightRegistry.keys()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/keys)
  - : An alias for [HighlightRegistry.values()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/values).
- [HighlightRegistry.set()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/set)
  - : Adds the given `Highlight` object to the registry with the given name, or updates the named `Highlight` object, if it already exists in the registry.
- [HighlightRegistry.values()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/values)
  - : Returns a new iterator object that yields the `Highlight` objects in the registry, in insertion order.

## Examples

### Registering a highlight

The following example demonstrates how to create ranges, instantiate a new `Highlight` object for them, and register the highlight using the `HighlightRegistry`, to style it on the page:

#### HTML

```html
<p id="foo">CSS Custom Highlight API</p>
```

#### CSS

```css
::highlight(my-custom-highlight) {
  background-color: peachpuff;
}
```

#### JavaScript

```js
const text = document.getElementById("foo").firstChild;

if (!CSS.highlights) {
  text.textContent =
    "The CSS Custom Highlight API is not supported in this browser!";
}

// Create a couple of ranges.
const range1 = new Range();
range1.setStart(text, 0);
range1.setEnd(text, 3);

const range2 = new Range();
range2.setStart(text, 21);
range2.setEnd(text, 24);

// Create a custom highlight for these ranges.
const highlight = new Highlight(range1, range2);

// Register the ranges in the HighlightRegistry.
CSS.highlights.set("my-custom-highlight", highlight);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry)

## See also

- [The CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
- [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) module
- [CSS Custom Highlight API: The Future of Highlighting Text Ranges on the Web](https://css-tricks.com/css-custom-highlight-api-early-look/)
