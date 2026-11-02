---
title: MDN — Highlight
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Highlight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04a1bd92c9f91b9400ffd7f3658e7306ff2d081ee145e99ee3c0e12534808272
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 351
---

# MDN — Highlight

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [Highlight: priority property](Web-API-Highlight-priority--40130940b4.md) · [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md) · [Range](Web-API-Range--ab92e795b9.md) · [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Highlight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Highlight`

## Reference text

The **`Highlight`** interface of the [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) is used to represent a collection of [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) instances to be styled using the API.

To style arbitrary ranges in a page, instantiate a new `Highlight` object, add one or more `AbstractRange` objects to it, and register it using the [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md).

A `Highlight` instance is a [`Set`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) that can hold one or more `AbstractRange` objects.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight)

## Constructor

- [Highlight()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/Highlight)
  - : Returns a newly created `Highlight` object.

## Instance properties

_The `Highlight` interface doesn't inherit any properties._

- [Highlight.priority](Web-API-Highlight-priority--40130940b4.md)
  - : A number that indicates the priority of this `Highlight` object. When multiple highlights overlap, the browser uses this priority to decide how to style the overlapping parts.
- [Highlight.size](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/size) *[read-only]*
  - : Returns the number of ranges in the `Highlight` object.
- [Highlight.type](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/type)
  - : An enumerated [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) used to specify the semantic meaning of the highlight. This allows assistive technologies to include this meaning when exposing the highlight to users.

## Instance methods

_The `Highlight` interface doesn't inherit any methods_.

- [Highlight.add()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/add)
  - : Add a new range to this highlight.
- [Highlight.clear()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/clear)
  - : Remove all ranges from this highlight.
- [Highlight.delete()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/delete)
  - : Remove a range from this highlight.
- [Highlight.entries()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/entries)
  - : Returns a new iterator object that contains each range in the highlight object, in insertion order.
- [Highlight.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/forEach)
  - : Calls the given callback once for each range in the highlight object, in insertion order.
- [Highlight.has()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/has)
  - : Returns a boolean asserting whether a range is present the highlight object or not.
- [Highlight.keys()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/keys)
  - : An alias for [Highlight.values()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/values).
- [Highlight.values()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/values)
  - : Returns a new iterator object that yields the ranges in the highlight object in insertion order.

## Examples

The following example demonstrates how specific parts of a block of text can be highlighted.

```html-nolint
<p class="foo">Lorem ipsum dolor sit amet consectetur adipisicing elit. Exercitationem
  sapiente non eum facere? Nam rem hic culpa, ipsa rerum ab itaque consectetur
  molestiae dolores vitae! Quo ex explicabo tempore? Tenetur.</p>
```

This JavaScript code creates [ranges](Web-API-Range--ab92e795b9.md), instantiates a new `Highlight` object for them, and [registers it](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/set) to be styled on the page:

```js
const parentNode = document.querySelector(".foo");
const textNode = parentNode.firstChild;

// Create a couple of ranges.
const range1 = new Range();
range1.setStart(textNode, 6);
range1.setEnd(textNode, 21);

const range2 = new Range();
range2.setStart(textNode, 57);
range2.setEnd(textNode, 71);

// Create a custom highlight for these ranges.
const highlight = new Highlight(range1, range2);

// Register the ranges in the HighlightRegistry.
CSS.highlights.set("my-custom-highlight", highlight);
```

The following CSS code snippet demonstrates how to style the registered custom highlight by using the [::highlight](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element:

```css
::highlight(my-custom-highlight) {
  background-color: peachpuff;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight)

## See also

- [The CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
- [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) module
- [CSS Custom Highlight API: The Future of Highlighting Text Ranges on the Web](https://css-tricks.com/css-custom-highlight-api-early-look/)
