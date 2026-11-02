---
title: MDN — Linking
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Linking
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f6f0f328b3d0475e11af89e665c7eaa61eec7186610982b72de41301d07111e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1068
---

# MDN — Linking

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`background-image` CSS property](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`clip-path` CSS property](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`fill` CSS property](../web-css/Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`filter` CSS property](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`mask` CSS property](../web-css/Web-CSS-Reference-Properties-mask--77707bece2.md) · [`outline` CSS property](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Linking) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/guides/linking/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/guides/linking/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

SVG allows for three kinds of linking:

- Linking from within an SVG to navigate to a new resource.
- Referencing an SVG resource, or a named view within it, for display in an `<img>`, another element, or via CSS.
- Referencing an SVG element for reuse within the current SVG. The element can be defined in the same SVG or an external SVG.

This guide covers all three.

## Linking out of an SVG document

The SVG [a](Web-SVG-Reference-Element-a--808a2fe716.md) element creates a hyperlink, much like the HTML [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element. In SVG it is a container, so you can wrap it around a single shape, a text string, or a whole [g](Web-SVG-Reference-Element-g--49134b8073.md) group, and the entire wrapped graphic becomes clickable.

The destination goes in the [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) attribute:

```html
<a href="https://example.com/">
  <circle cx="50" cy="50" r="40" />
</a>
```

You may encounter [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) used for the destination in older code. That attribute is deprecated: use plain `href` instead.

The SVG `<a>` element also takes the [download](Web-SVG-Reference-Attribute-download--aca20862fc.md), `hreflang`, `ping`, `referrerpolicy`, `rel`, and `type` attributes, matching the HTML `<a>` element. Support for them lags behind the HTML versions and differs from one attribute to the next, so check the [browser compatibility table](Web-SVG-Reference-Element-a--808a2fe716.md) for `<a>` before relying on any of them.

Unlike HTML, SVG gives links no default appearance: a linked shape or text string looks exactly like an unlinked one. Style the link states yourself with CSS so the link is discoverable and its focus state is visible.

### Linked shape and text

This example links a circle and a text label, and uses CSS to give both a hover and focus state.

```html
<svg
  viewBox="0 0 220 100"
  width="220"
  height="100"
  xmlns="http://www.w3.org/2000/svg">
  <a href="https://example.com/">
    <title>A circle element</title>
    <circle cx="50" cy="50" r="40" />
  </a>

  <a href="https://example.com/">
    <text x="110" y="56">Text link</text>
  </a>
</svg>
```

Since a shape doesn't have any text for use by assistive technologies, we give the circle link an accessible name with a [title](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/title) element inside the `<a>`.

The CSS below gives both links a default fill color and changes that color on hover and on keyboard focus. The [outline](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md) gives focus a second, non-color indicator, and the [fill](../web-css/Web-CSS-Reference-Properties-fill--2112d9f858.md) change keeps the focus state visible even where `outline` is not rendered on SVG elements.

```css
a circle,
a text {
  fill: steelblue;
}

a text {
  text-decoration: underline;
}

a:hover circle,
a:focus-visible circle,
a:hover text,
a:focus-visible text {
  fill: crimson;
}

a:focus-visible {
  outline: 2px solid black;
  outline-offset: 2px;
}
```

Hover over either link, or press <kbd>Tab</kbd> to give it keyboard focus:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Linking)

### Setting the link `target` window

The [target](Web-SVG-Reference-Attribute-target--5f8dfd85b0.md) attribute names the browsing context the linked document should open in: `_self` (the default), `_blank`, `_parent`, or `_top`.

This matters most when the SVG is embedded in an HTML page with [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), or [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md). Such an SVG is a separate document in its own browsing context, so by default the linked page loads _inside_ that embedded frame. Since the frame is usually sized to the graphic, and may be only a few pixels wide, the new page is left scrolled and clipped to the point of being unusable. Add `target="_top"` to replace the whole page instead.

In `page1.html`:

```html
<p>This is an SVG button:</p>
<object width="100" height="50" type="image/svg+xml" data="button.svg"></object>
```

In `button.svg`:

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50">
  <a href="page2.html" target="_top">
    <title>Go to page 2</title>
    <rect width="100" height="50" fill="steelblue" />
    <text x="50" y="30" fill="white" text-anchor="middle">Page 2</text>
  </a>
</svg>
```

Use `target="_parent"` to replace only the immediately containing document, which differs from `_top` when the SVG is nested more than one frame deep.

> [!NOTE]
> Links are only active while the SVG is being displayed as a document — inline in HTML, or embedded with `<object>`, `<iframe>`, or `<embed>`. When an SVG is used as an image, with [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), the SVG [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md) element, or a CSS property such as [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), it is rendered in a secure, non-interactive mode: links can't be activated and scripts don't run. See [SVG as an image](Web-SVG-Guides-SVG_as_an_image--52f4d00795.md).

## Linking into an SVG document

Appending a fragment identifier to an SVG URL lets a link, or an embedding element, select which part of the graphic is shown. This is how you crop or zoom into an SVG without editing the file or shipping several copies of it.

### Named views with `<view>`

The [view](Web-SVG-Reference-Element-view--f948f2ea23.md) element defines a "named view": a part of an SVG that can be referenced by its `id` attribute. The element takes a [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute, and optionally a [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md), which override the ones on the root [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md) element when the view's [id](Web-SVG-Reference-Attribute-id--f062a99cbc.md) is used as the URL fragment.

In `shapes.svg`:

```html
<svg viewBox="0 0 300 100" xmlns="http://www.w3.org/2000/svg">
  <view id="first" viewBox="0 0 100 100" />
  <circle cx="50" cy="50" r="40" fill="red" />

  <view id="second" viewBox="100 0 100 100" />
  <circle cx="150" cy="50" r="40" fill="green" />

  <view
    id="third"
    viewBox="200 0 100 100"
    preserveAspectRatio="xMidYMid meet" />
  <circle cx="250" cy="50" r="40" fill="blue" />
</svg>
```

Referencing `shapes.svg#third` now shows only the blue circle:

```html
<img src="shapes.svg" width="300" height="100" alt="Three circles" />
<img src="shapes.svg#third" width="100" height="100" alt="A blue circle" />
```

The same fragment works anywhere the file's URL appears, including an `<a href>` pointing at the SVG file, an `<iframe>`, and CSS [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md) references.

### Views defined in the URL with `svgView()`

If you can't edit the SVG file to add a `<view>` element, you can directly specify the view in the fragment itself using the `svgView()` syntax, passing `viewBox()` and, optionally, `preserveAspectRatio()`:

```plain
shapes.svg#svgView(viewBox(200,0,100,100))
shapes.svg#svgView(viewBox(200,0,100,100);preserveAspectRatio(xMidYMid))
```

Such a fragment goes wherever the file's URL goes. Both of these crop the same `shapes.svg` to its blue circle, without the file declaring a `<view>` for it:

```html
<img
  src="shapes.svg#svgView(viewBox(200,0,100,100))"
  width="100"
  height="100"
  alt="A blue circle" />
```

```css
.blue-circle {
  width: 100px;
  height: 100px;
  background-image: url("shapes.svg#svgView(viewBox(200,0,100,100))");
}
```

Quote the URL in CSS: an unquoted [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md) can't contain the parentheses that `svgView()` needs.

Prefer a named `<view>` when you control the file: it keeps the view definition with the graphic, and it can be changed without updating every URL that points to it.

## Referencing content within a document

The third kind of link is internal: SVG elements point at other elements by ID, in the same document or in an external one.

- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) draws an element defined elsewhere: `<use href="#icon" />`. The reference can be external too, which is the basis of the SVG sprite pattern: `<use href="icons.svg#search" />`.
- Gradients, patterns, filters, masks, and clip paths are referenced with the CSS [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md) function, either from a presentation attribute or from CSS: `fill="url(#gradient)"`, `filter="url(#blur)"`, `clip-path: url(#clip-shape)`.
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) lays text along a path referenced with `href`, and [mpath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mpath) takes its motion path the same way.

A few restrictions apply to references that leave the document:

- External references must be [same-origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) with the referencing document. There is no way to opt into a cross-origin reference.
- `<use>` with an external file is widely supported, but `<use>` pointing at a `data:` URL is not: browsers that once allowed it have since dropped it. See the [browser compatibility table](Web-SVG-Reference-Element-use--b16e1da4ab.md) for `<use>`.
- Naming the external file without a fragment, to pull in its root element, is not supported everywhere. Always include a fragment identifier naming the element you want.
- Referencing an external SVG from the CSS [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md), [mask](../web-css/Web-CSS-Reference-Properties-mask--77707bece2.md), and [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) properties is supported less widely than the SVG attributes are. Check the compatibility table for the feature you plan to use.

## See also

- SVG [a](Web-SVG-Reference-Element-a--808a2fe716.md), [use](Web-SVG-Reference-Element-use--b16e1da4ab.md), and [view](Web-SVG-Reference-Element-view--f948f2ea23.md) elements
- SVG [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) and [target](Web-SVG-Reference-Attribute-target--5f8dfd85b0.md) attributes
- HTML [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element
- [SVG as an image](Web-SVG-Guides-SVG_as_an_image--52f4d00795.md)
- [SVG and CSS](Web-SVG-Tutorials-SVG_from_scratch-SVG_and_CSS--c29a83cbd4.md)
