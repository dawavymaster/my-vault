---
title: 'MDN — Highlight: priority property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 746655e0e2fc39855470c639cfdc657f2cfdee5a9140cecafbfca0608190efa4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 314
---

# MDN — Highlight: priority property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [Highlight](Web-API-Highlight--e905df009d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlight/priority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlight/priority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Highlight.priority`

## Reference text

The `priority` property of the [Highlight](Web-API-Highlight--e905df009d.md) interface is a number used to determine which highlight's styles should be used to resolve style conflicts in overlapping parts. Highlights with a higher `priority` number have preference over those with a lower `priority`.

It is possible to create [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) objects that overlap in a document.

When overlapping ranges are used by multiple different [Highlight](Web-API-Highlight--e905df009d.md) objects, and when those highlights are styled using [::highlight](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-elements, this may lead to conflicting styles.

If two text ranges overlap and are both highlighted using the [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md), and if they're both styled using the `color` CSS property, the browser needs to decide which color should be used for styling the text in the overlapping part.

If no `priority` is set, all highlights have the same priority, and the browser chooses the most recently registered highlight to style the overlapping parts.

Note that all the styles of a highlight are applied and the browser only needs to resolve conflicts when the same CSS properties are used by multiple overlapping highlights. The highlight style conflict resolution also does not depend on the order in which the [::highlight](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-elements rules appear in the source, or whether or not CSS properties are marked as `!important`.

## Value

An integer.

## Examples

### Default priority

#### HTML

```html
<p>Time is an illusion. Lunchtime doubly so.</p>
```

#### CSS

```css
::highlight(highlight-2) {
  color: blue;
}

::highlight(highlight-1) {
  color: white;
  background: orange;
}
```

#### JavaScript

```js
const text = document.querySelector("p").firstChild;

// Create two overlapping highlights
const range1 = new Range();
range1.setStart(text, 5);
range1.setEnd(text, 25);

const range2 = new Range();
range2.setStart(text, 15);
range2.setEnd(text, 35);

const highlight1 = new Highlight(range1);
const highlight2 = new Highlight(range2);

CSS.highlights.set("highlight-1", highlight1);
CSS.highlights.set("highlight-2", highlight2);
```

#### Result

As seen below, by default, the part of the text node where the two registered highlights overlap is displayed in blue because `highlight-2` is registered after `highlight-1`. The background color defined by `highlight-1` includes the entire `range1` range because it does not conflict with another background color.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority)

### Setting priority

#### HTML

```html
<button id="prioritize-1" type="button">Prioritize 1</button>
<button id="prioritize-2" type="button">Prioritize 2</button>
<button id="reset" type="button">Reset</button>
<p>Time is an illusion. Lunchtime doubly so.</p>
```

#### CSS

```css
::highlight(highlight-1) {
  background-color: blue;
  color: white;
}

::highlight(highlight-2) {
  background-color: orange;
}
```

#### JavaScript

```js
const text = document.querySelector("p").firstChild;

// Create two overlapping highlights
const range1 = new Range();
range1.setStart(text, 5);
range1.setEnd(text, 25);

const range2 = new Range();
range2.setStart(text, 15);
range2.setEnd(text, 35);

const highlight1 = new Highlight(range1);
const highlight2 = new Highlight(range2);

CSS.highlights.set("highlight-1", highlight1);
CSS.highlights.set("highlight-2", highlight2);

// Add buttons to change the highlight priority.
const prioritize1 = document.querySelector("#prioritize-1");
const prioritize2 = document.querySelector("#prioritize-2");
const reset = document.querySelector("#reset");

prioritize1.addEventListener("click", () => {
  highlight1.priority = 1;
  highlight2.priority = 0;
});

prioritize2.addEventListener("click", () => {
  highlight1.priority = 0;
  highlight2.priority = 1;
});

reset.addEventListener("click", () => {
  highlight1.priority = 0;
  highlight2.priority = 0;
});
```

#### Result

As seen below, by default, the part of the text node where the two registered highlights overlap is displayed in blue because `highlight-2` is registered after `highlight-1`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/priority)

## See also

- [The CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
- [CSS Custom Highlight API: The Future of Highlighting Text Ranges on the Web](https://css-tricks.com/css-custom-highlight-api-early-look/)
