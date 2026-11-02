---
title: MDN — Pseudo-elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 416c2ccdf6f5fc80bcdea34b3474b4c9731e288fe0a2aede7000c2cf3e5ed474
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1427
---

# MDN — Pseudo-elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Top layer](../glossary/Glossary-Top_layer--ad70cac781.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [WebVTT API](../web-api/Web-API-WebVTT_API--99a8487691.md) · [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/pseudo-elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/pseudo-elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- spec-urls: `['https://drafts.csswg.org/css-pseudo/', 'https://drafts.csswg.org/css-position-4/', 'https://drafts.csswg.org/css-shadow-parts/', 'https://w3c.github.io/webvtt/']`

## Reference text

A CSS **pseudo-element** is a keyword added to a selector that lets you style a specific part of the selected element(s).

> [!NOTE]
> This page is an index of all pseudo-elements in CSS. The [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) page introduces the module that defines some, but not all, of these pseudo-elements.

## Syntax

```css
selector::pseudo-element {
  property: value;
}
```

For example, [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md) can be used to change the font of the first line of a paragraph.

```css
/* The first line of every <p> element. */
p::first-line {
  color: blue;
  text-transform: uppercase;
}
```

Double colons (`::`) are used for pseudo-elements. This distinguishes pseudo-elements from [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) that use a single colon (`:`) in their notation. Note, browsers support single colon syntax for the original four pseudo-elements: `::before`, `::after`, `::first-line`, and `::first-letter`.

Pseudo-elements do not exist independently. The element of which a pseudo-element is a part is called its _originating element_. A pseudo-element must appear after all the other components in the [complex](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) or [compound](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) selector. The last element in the selector is the originating element of the pseudo-element. For example, you can select a paragraph's first line using `p::first-line` but not the first-line's children. So `p::first-line > *` is invalid.

A pseudo-element can be selected based on the current state of the originating element. For example, `p:hover::first-line` selects the first line (pseudo-element) of a paragraph when the paragraph itself is being hovered (pseudo-class).

The specifications allow some pseudo-elements to be selected based on the current state of the originating element. In these cases, the pseudo-element is selected only when it is in the same state. For example, `::picker(select):hover` selects the currently hovered descendant of a customizable [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, excluding the first [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) child, which is not selected by the [::picker()](Web-CSS-Reference-Selectors--picker--632a8466e4.md) pseudo-element. Note, however, that when a [selector list](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) contains an invalid selector, the entire style block is ignored, so make sure the state you're including is supported on the pseudo-element to which it is attached.

## Typographic pseudo-elements

- [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)
  - : The first line-box of the originating element.
- [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
  - : The first letter, number, or symbol character on the first line of its originating element.
- [::cue](Web-CSS-Reference-Selectors--cue--e711c48982.md)
  - : The [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) cues within a selected element.
    This can be used to [style captions and other cues](../web-api/Web-API-WebVTT_API--99a8487691.md) in media with VTT tracks.
    The [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module also defines the `::postfix` and `::prefix` sub-pseudo elements. These are not yet supported by any browser.

## Highlight pseudo-elements

Selects document sections based on content and document status, enabling those areas to be styled differently to indicate that status to the user.

- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
  - : A portion of text that the browser thinks is grammatically incorrect.
- [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight)
  - : The elements in the [highlight registry](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights_static). It is used to create custom highlights.
- [::search-text](Web-CSS-Reference-Selectors--search-text--19a297121d.md)
  - : Search results identified by the user agent's "Find" or "Find in page" text search feature.
- [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)
  - : The portion of a document that has been selected.
- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
  - : A portion of text that the browser thinks is misspelled.
- [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text)
  - : The document's target element. The target element is identified using the [URL's fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md) identifier.

## Tree-Abiding pseudo-elements

These pseudo-elements behave like regular elements, fitting seamlessly within the box model. They act as a child element that can be styled directly within the originating element hierarchy.

- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
  - : Creates a pseudo-element that is the first child of the selected element.
- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)
  - : Creates a pseudo-element that is the last child of the selected element.
- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)
  - : Each column fragment of a [multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md).
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)
  - : The automatically generated marker box of a list item.
- [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
  - : The backdrop of the originating element rendered in the [top layer](../glossary/Glossary-Top_layer--ad70cac781.md).
- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
  - : Creates a button that can control the scrolling of the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) to which it is applied.
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
  - : Creates a pseudo-element that is a scroll marker — a scroll target button for its originating element nested in a scroll-marker group.
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
  - : Generates a container before or after a scroll container to contain the [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-elements generated on the element or its descendants.

## Element-backed pseudo-elements

These pseudo-elements are real elements that are not otherwise selectable.

- [::details-content](Web-CSS-Reference-Selectors--details-content--8112353307.md)
  - : The expandable/collapsible contents of a [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.
- [::part()](Web-CSS-Reference-Selectors--part--625ff4ec86.md)
  - : Any element within a [shadow tree](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) that has a matching [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute.
- [::slotted()](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)
  - : Any element placed into a slot inside an HTML template.

## Form-related pseudo-elements

The pseudo-elements are related to form controls.

- [::checkmark](Web-CSS-Reference-Selectors--checkmark--484255a519.md)
  - : Targets the checkmark placed inside the currently-selected `<option>` element of a [customizable select element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) to provide a visual indication of which one is selected.
- [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button)
  - : The button of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of [`type="file"`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md).
- [::picker()](Web-CSS-Reference-Selectors--picker--632a8466e4.md)
  - : The picker part of an element, for example the drop-down picker of a [customizable select element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md).
- [::picker-icon](Web-CSS-Reference-Selectors--picker-icon--64747071f7.md)
  - : The picker icon inside form controls that have an icon associated with them. In the case of a [customizable select element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), it selects the arrow that points down when the select is closed.
- [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md)
  - : The placeholder text in an input field.

## Alphabetical index

Pseudo-elements defined by a set of CSS specifications include the following:

A

- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)

B

- [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)

C

- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)
- [::checkmark](Web-CSS-Reference-Selectors--checkmark--484255a519.md)
- [::cue](Web-CSS-Reference-Selectors--cue--e711c48982.md) (and [::cue()](Web-CSS-Reference-Selectors--cue--e711c48982.md))

D

- [::details-content](Web-CSS-Reference-Selectors--details-content--8112353307.md)

F

- [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button)
- [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
- [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)

G

- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)

H

- [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight)

M

- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)

P

- [::part()](Web-CSS-Reference-Selectors--part--625ff4ec86.md)
- [::picker()](Web-CSS-Reference-Selectors--picker--632a8466e4.md)
- [::picker-icon](Web-CSS-Reference-Selectors--picker-icon--64747071f7.md)
- [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md)

S

- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)
- [::slotted()](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)
- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)

T

- [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text)

V

- [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition)
- [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md)
- [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md)
- [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md)
- [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md)

### Non-standard pseudo-elements

Non-standard vendor-prefixed pseudo-elements include:

#### `-moz-` prefix

- [::-moz-color-swatch](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-color-swatch)
- [::-moz-focus-inner](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-focus-inner)
- [::-moz-list-bullet](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-list-bullet)
- [::-moz-list-number](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-list-number)
- [::-moz-meter-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-meter-bar)
- [::-moz-progress-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-progress-bar)
- [::-moz-range-progress](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-progress)
- [::-moz-range-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-thumb)
- [::-moz-range-track](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-track)

#### `-webkit-` prefix

- [::-webkit-inner-spin-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-inner-spin-button)
- [::-webkit-meter-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-bar)
- [::-webkit-meter-even-less-good-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-even-less-good-value)
- [::-webkit-meter-inner-element](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-inner-element)
- [::-webkit-meter-optimum-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-optimum-value)
- [::-webkit-meter-suboptimum-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-suboptimum-value)
- [::-webkit-progress-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-bar)
- [::-webkit-progress-inner-element](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-inner-element)
- [::-webkit-progress-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-progress-value)
- [::-webkit-scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-scrollbar)
- [::-webkit-search-cancel-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-search-cancel-button)
- [::-webkit-search-results-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-search-results-button)
- [::-webkit-slider-runnable-track](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-slider-runnable-track)
- [::-webkit-slider-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-slider-thumb)

## Nesting pseudo-elements

You can chain some pseudo-element selectors together to style pseudo-elements nested inside other pseudo-elements. The following nested pseudo-element combinations are supported:

- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)
  - `::after::marker`: Selects the [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element of an `::after` pseudo-element, when `::after` is styled as a list item, with [display: list-item](https://developer.mozilla.org/en-US/docs/Web/CSS/display).
- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
  - `::before::marker`: Selects the [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element of a `::before` pseudo-element, when `::before` is styled as a list item, with [display: list-item](https://developer.mozilla.org/en-US/docs/Web/CSS/display).

Check out the individual pseudo-element reference pages for examples and browser compatibility information.

## Highlight pseudo-elements inheritance

[Highlight pseudo-elements](#highlight_pseudo-elements), such as [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md), [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text), [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight), [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error), and [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error), follow a consistent inheritance model that differs from [regular element inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md).

When you apply styles to highlight pseudo-elements, they inherit from both:

1. Their parent elements (following normal inheritance).
2. The highlight pseudo-elements of their parent elements (following highlight inheritance).

This means that if you style both a parent element's highlight pseudo-element and a child element's highlight pseudo-element, the child's highlighted text will combine properties from both sources.

Here is a concrete example.

First, we have some HTML that includes two nested [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements. Some of the included text content is contained directly inside the parent `<div>`, and some is nested inside the child `<div>`.

```html live-sample___highlight_inheritance
<div class="parent">
  Parent text
  <div class="child">Child text</div>
</div>
```

Next we include some CSS, which selects the parent and child `<div>` elements separately and gives them different [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values, and selects the parent and child's selected text ([::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)). This gives each `<div>` a different [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and sets a different text `color` on the parent selection.

```css live-sample___highlight_inheritance
/* Style for the parent element */
.parent {
  color: blue;
}

/* Style for the parent's selected text */
.parent::selection {
  background-color: yellow;
  color: red;
}

/* Style for the child element */
.child {
  color: green;
}

/* Style for the child's selected text */
.child::selection {
  background-color: orange;
}
```

The example renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements)

Try selecting the text in both the parent and child elements. Notice that:

1. When you select the parent text, it uses the yellow background and red text color defined in `.parent::selection`.
2. When you select the child text, it uses:
   - The orange background from `.child::selection`.
   - The red text color inherited from the parent's `::selection` pseudo-element.

This demonstrates how the child's highlight pseudo-element inherits from both its parent element and the parent's highlight pseudo-element.

[CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) in highlight pseudo-elements inherit from their originating element (the element they're being applied to), not through the highlight inheritance chain. For example:

```css
:root {
  --selection-color: lightgreen;
}

::selection {
  color: var(--selection-color);
}

.blue {
  --selection-color: blue;
}
```

When using the universal selector with highlight pseudo-elements, it prevents highlight inheritance. For example:

```css
/* This prevents highlight inheritance */
*::selection {
  color: lightgreen;
}

/* Prefer this to allow inheritance */
:root::selection {
  color: lightgreen;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-elements)

## See also

- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [Learn: Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
- [Inheritance changes for CSS selection styling](https://developer.chrome.com/blog/selection-styling) - Detailed explanation of the highlight pseudo-elements inheritance model changes in Chrome 134
