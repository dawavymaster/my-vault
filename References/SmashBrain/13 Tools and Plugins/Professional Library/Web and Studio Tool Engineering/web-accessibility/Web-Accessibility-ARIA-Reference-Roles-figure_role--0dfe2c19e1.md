---
title: 'MDN — ARIA: figure role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/figure_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a43de2e44822ee500e347dc0aee70017d46ac8f82139fe0f20d4ec7fbd322c35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 576
---

# MDN — ARIA: figure role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<figcaption>` HTML figure caption element](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md) · [`<figure>` HTML figure with optional caption element](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/figure_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/figure_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/figure_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#figure`

## Reference text

The ARIA `figure` role can be used to identify a figure inside page content where appropriate semantics do not already exist. A figure is generally considered to be one or more images, code snippets, or other content that puts across information in a different way to a regular flow of text.

## Description

A `figure` is a perceivable section of content that typically contains a graphical document, images, code snippets, or example text. The parts of a figure MAY be user-navigable. Any content that should be grouped together and consumed as a figure (which could include images, video, audio, code snippets, or other content) can be identified as a figure using `role="figure"`.

```html
<div role="figure" aria-labelledby="caption">
  <img src="image.png" alt="put image description here" />
  <p id="caption">Figure 1: The caption</p>
</div>
```

In the above example, we have a figure that consists of two separate content items — an image and a caption. This is wrapped by a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element that identifies the content as a figure using `role="figure"`.

For HTML, use the [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) and [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md) elements. The figcaption will serve as the accessible name for the figure. When not using HTML, or when retrofitting legacy HTML, use the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) on the figure, pointing to the figure's caption.
If there is no visible caption, [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) can be used.

```html
<div role="figure" aria-labelledby="figure-1">
  …
  <p id="figure-1">Text that describes the figure.</p>
</div>
```

- Use `aria-labelledby` when the text is a concise label.
- Use [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) when the text is a longer description.
- Use [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) when there is no visible figure caption.

This can be done semantically, without ARIA, with HTML's [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) element along with [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md).

```html
<figure>
  <img src="image.png" alt="put image description here" />
  <figcaption>Figure 1: The caption</figcaption>
</figure>
```

> [!NOTE]
> If at all possible in your work, you should use the appropriate semantic HTML elements to mark up a figure and its caption — [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) and [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md).

### Associated WAI-ARIA roles, states, and properties

- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
  - : The id of an element containing reference text serving as a caption.
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : The id of an element containing text serving as a label.
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : If there is no element containing text that could serve as a label, you can add the label directly as a value on the `aria-label` on the element with the `figure` role or on the `<figure>` element.

### Keyboard interactions

No role specific keyboard interactions.

### Required JavaScript features

No role specific JavaScript requirements. If you don't have control over the HTML semantics, you can improve the accessibility of HTML by adding these roles and properties with JavaScript.

## Examples

We could extend the initial example on the page to also identify a paragraph that provides a descriptive label for the figure by referencing its ID in `aria-labelledby`:

```html
<div role="figure" aria-labelledby="figure-1">
  <img
    src="diagram.png"
    alt="diagram showing the four layers of awesome and their relative priority order —
        music, cats, nature, and ice cream" />
  <pre>
`
        let awesome = ['music', 'cats', 'nature', 'ice cream'];
      `</pre>
  <p id="figure-1">Figure 1: The four layers of awesome.</p>
</div>
```

## Best practices

Only use `role="figure"` if you have to — for example if you don't have control over your HTML but are able to improve accessibility dynamically after the fact with JavaScript.

If at all possible, you should use the appropriate semantic HTML elements to mark up a figure and its caption — [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) and [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md). For example, our above example should be rewritten as follows:

```html
<figure>
  <img
    src="diagram.png"
    alt="diagram showing the four layers of awesome and their relative priority order —
         music, cats, nature, and ice cream" />
  <pre>
`
    let awesome = ['music', 'cats', 'nature', 'ice cream'];
  `</pre>
  <figcaption>Figure 1: The four layers of awesome.</figcaption>
</figure>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/figure_role)

## See also

- [Accessibility Object Model](https://wicg.github.io/aom/spec/)
- [ARIA in HTML](https://w3c.github.io/html-aria/)
- [HTML `<figure>` element](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md)
- [HTML `<figcaption>` element](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md)
