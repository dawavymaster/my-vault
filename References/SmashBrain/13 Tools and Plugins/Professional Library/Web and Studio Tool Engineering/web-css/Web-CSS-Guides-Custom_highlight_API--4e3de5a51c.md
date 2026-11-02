---
title: MDN — CSS custom highlight API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_highlight_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4499cdddcb30135faa023d670566822d3b3989cf2c7b139862b02fcfaff1166f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — CSS custom highlight API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](../web-api/Web-API-AbstractRange--8f0fb9eb09.md) · [CSS](../web-api/Web-API-CSS--1356f1370b.md) · [CSS Custom Highlight API](../web-api/Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [Highlight](../web-api/Web-API-Highlight--e905df009d.md) · [HighlightRegistry](../web-api/Web-API-HighlightRegistry--c038f8c5b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_highlight_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/custom_highlight_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/custom_highlight_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-highlight-api-1/`

## Reference text

The **CSS custom highlight API** module provides a programmatic way to target specific ranges of text defined by range objects, without affecting the underlying DOM structure. The range objects can then be selected via `::highlight()` pseudo-elements, and have highlight styles added and removed. The features of this module can create highlight effects similar to how text editors highlight spelling or grammar errors, and code editors highlight syntax errors.

The CSS Custom Highlight API extends the concept of other highlight pseudo-elements such as [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md), [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error), [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error), and [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text) by providing a way to create arbitrary text ranges (defined as [Range](../web-api/Web-API-Range--ab92e795b9.md) objects in JavaScript) and style them via CSS, rather than being limited to browser-defined ranges.

## Custom highlight API in action

To enable styling text ranges on a webpage using the CSS Custom Highlight API, you create a [Range](../web-api/Web-API-Range--ab92e795b9.md) object, then a [Highlight](../web-api/Web-API-Highlight--e905df009d.md) object for the range. After registering the highlight using the [HighlightRegistry.set()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/set) method, you can then select the range using the [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element. The name defined in the `set()` method is used as the parameter of the `::highlight()` pseudo-element selector to select that range. The range selected by the `::highlight()` pseudo-element can be styled using a [limited number of properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::highlight#allowable_properties).

```html-nolint hidden
<h1>Directions</h1>
<h2>Lincoln Memorial to Martin Luther King, Jr. Memorial</h2>
<ol><li>Head south on Lincoln Memorial Circle</li
  ><li>Turn right toward Independence Ave</li
  ><li>Turn left onto Independence Ave</li
  ><li>Turn right onto West Basin Dr</li
  ><li>Look up when you reach 64 Independence Ave!</li>
</ol>
<hr />
<label
  >Number of steps completed:
  <input type="number" min="0" max="5" value="0" id="currentStep" />
</label>
```

This example uses the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property to strike through the `steps` highlight range defined by our JavaScript:

```css
::highlight(steps) {
  text-decoration: line-through;
  color: blue;
}
```

We create a `Range` with a start and end node (which is the same node in this case). We then set this range as the `Highlight` using the `set()` method of the CSS `HighlightRegistry` interface.

```js
const rangeToHighlight = new Range();
const list = document.querySelector("ol");
rangeToHighlight.setStart(list, 0);
rangeToHighlight.setEnd(list, 0);

CSS.highlights.set("steps", new Highlight(rangeToHighlight));
```

An event listener updates the end of the highlighted range when the number of completed steps changes:

```js
const currentPositionSlider = document.querySelector("input");
currentPositionSlider.addEventListener("change", (e) => {
  rangeToHighlight.setEnd(list, e.target.value);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_highlight_API)

## Reference

### Pseudo-elements

- [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight)

### Interfaces

- [Highlight](../web-api/Web-API-Highlight--e905df009d.md)
- [HighlightRegistry](../web-api/Web-API-HighlightRegistry--c038f8c5b8.md)

### Interface extensions

This module adds properties and methods to interfaces defined in other specifications.

- [CSS](../web-api/Web-API-CSS--1356f1370b.md)
  - [CSS.highlights](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights)

## Guides

- [CSS custom highlight API](../web-api/Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
  - : The concepts and usage of the CSS custom highlight API, including creating `Range` and `Highlight` objects, registering the highlights using the `HighlightRegistry`, and styling the highlights using the `::highlight()` pseudo-element.

## Related concepts

- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
- [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)
- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
- [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text)
- [AbstractRange](../web-api/Web-API-AbstractRange--8f0fb9eb09.md) interface
- [Range](../web-api/Web-API-Range--ab92e795b9.md) interface and [Range()](https://developer.mozilla.org/en-US/docs/Web/API/Range/range) constructor
- [Text fragments](../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md)
- [FragmentDirective](https://developer.mozilla.org/en-US/docs/Web/API/FragmentDirective) interface

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_highlight_API)

## See also

- [CSS pseudo-element module](Web-CSS-Guides-Pseudo-elements--65c0340b34.md)
- [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) APIs
