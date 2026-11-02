---
title: MDN — `frame-sizing` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d3a6fc0b0ba2b819bc977dd6e62cf742e6073a49bee0239843e93eb24602814
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 634
upstream_status:
- experimental
---

# MDN — `frame-sizing` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: requestResize() method](../web-api/Web-API-Window-requestResize--cc00748f9d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`width` CSS property](Web-CSS-Reference-Properties-width--b5ceaed3be.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/frame-sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/frame-sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.frame-sizing`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing)

The **`frame-sizing`** [CSS](Web-CSS--2f6ea8623d.md) property can be used to set an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element's horizontal or vertical size to equal the layout size of its embedded document in the same dimension, but only if the embedded document has opted in to sharing its size information.

## Syntax

```css
/* Keyword values */
frame-sizing: auto;
frame-sizing: content-width;
frame-sizing: content-height;
frame-sizing: content-inline-size;
frame-sizing: content-block-size;

/* Global values */
frame-sizing: inherit;
frame-sizing: initial;
frame-sizing: revert;
frame-sizing: revert-layer;
frame-sizing: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The initial value. The `<iframe>` element's size is not affected by the layout size of its embedded document.
- `content-width`
  - : The `<iframe>` element's [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) is set to the layout width of its embedded document.
- `content-height`
  - : The `<iframe>` element's [height](Web-CSS-Reference-Properties-height--40f535d07f.md) is set to the layout height of its embedded document.
- `content-inline-size`
  - : The `<iframe>` element's [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) is set to the layout size of its embedded document in the inline direction.
- `content-block-size`
  - : The `<iframe>` element's [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size) is set to the layout size of its embedded document in the block direction.

## Description

For security and privacy reasons, [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements do not by default expose any information to the parent document about the size of the content in the document they are embedding.

To enable responsive sizing of [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements based on their content, the [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) tag can be included in an embedded document to opt it in to sharing its size information with the parent document. The `frame-sizing` property can then be set on the `<iframe>` to cause it to adopt the same horizontal or vertical size as the embedded document's actual content size (termed the **internal layout intrinsic size** in the spec, but abbreviated to "layout size" in our documentation). The document content will then fit seamlessly into the embedding `<iframe>`, avoiding unnecessary scrollbars.

The `frame-sizing` property can take values of `content-width` or `content-height` to cause the `<iframe>` element's `width` or `height` to adopt the embedded document's layout width or layout height, respectively.

There are also logical equivalents available — `frame-sizing` can take values of `content-inline-size` or `content-block-size` to cause the `<iframe>` element's `inline-size` or `block-size` to adopt the embedded document's inline size or block size, respectively. The block or inline direction is determined by the `<iframe>` element's [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), not that of the embedded document's content.

To resize the `<iframe>` dynamically as the embedded document changes layout size, you can call the [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md) method from the embedded document to make it report an updated size.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing)

## Examples

### Basic usage

This example demonstrates usage of the `frame-sizing` property.

We have two documents, the main `index.html` document, and the embedded `frame.html` document.

#### The main `index.html`

The `index.html` document's HTML contains a heading and an `<iframe>`, into which is embedded the `frame.html` document:

```html
<h1>Responsive iframes — basic example</h1>

<iframe src="frame.html"></iframe>
```

In the `index.html` CSS, we give the `<iframe>` a `frame-sizing` value of `content-block-size`. Because the `<iframe>` has a horizontal `writing-mode`, its `height` will be set to the embedded document's layout height.

```css
iframe {
  frame-sizing: content-block-size;
  border: 2px solid gray;
}
```

#### The embedded `frame.html`

The `frame.html` document contains a heading and some paragraphs. More significantly, however, it includes the `<meta name="responsive-embedded-sizing" />` tag, which opts it in to sharing its content layout size with the parent document.

```html
<head>
  ...

  <meta name="responsive-embedded-sizing" />

  ...
</head>
<body>
  <h1>This is my frame</h1>
  <p>This is the content of my discontent.</p>
  <p>This is some more content.</p>
</body>
```

#### Result

Open our [basic responsive `<iframe>` sizing demo](https://mdn.github.io/dom-examples/responsive-iframe-sizing/basic/) in a separate tab to see it in action ([see the source code](https://github.com/mdn/dom-examples/tree/main/responsive-iframe-sizing/basic)).

Even though no explicit `height` has been set on the `<iframe>`, it is sized to the right height to exactly contain its embedded document, with no scroll bars.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/frame-sizing)

## See also

- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md)
- [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md)
