---
title: MDN — `background-clip` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e384aebce9069a01279548010edb196d9ea891fe705be26fa6519a7cd212f036
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 446
---

# MDN — `background-clip` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [`@supports` CSS at-rule](Web-CSS-Reference-At-rules--supports--839e2c398e.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-clip/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-clip/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.background-clip`

## Reference text

The **`background-clip`** [CSS](Web-CSS--2f6ea8623d.md) property sets whether an element's background extends underneath its border box, padding box, or content box.

[MDN InteractiveExample — CSS Demo: background-clip](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

```css interactive-example-choice
background-clip: border-box;
```

```css interactive-example-choice
background-clip: padding-box;
```

```css interactive-example-choice
background-clip: content-box;
```

```css interactive-example-choice
background-clip: text;
color: transparent;
text-shadow: none;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">This is the content of the element.</div>
</section>
```

```css interactive-example
#example-element {
  background-image: url("/shared-assets/images/examples/leopard.jpg");
  color: white;
  text-shadow: 2px 2px black;
  padding: 20px;
  border: 10px dashed #333333;
  font-size: 2em;
  font-weight: bold;
}
```

## Syntax

```css
/* Keyword values */
background-clip: border-box;
background-clip: padding-box;
background-clip: content-box;
background-clip: text;
background-clip: border-area;

/* Global values */
background-clip: inherit;
background-clip: initial;
background-clip: revert;
background-clip: revert-layer;
background-clip: unset;
```

### Values

- `border-box`
  - : The background extends to the outside edge of the border (but underneath the border in z-ordering).
- `padding-box`
  - : The background extends to the outside edge of the padding. No background is drawn beneath the border.
- `content-box`
  - : The background is painted within (clipped to) the content box.
- `text`
  - : The background is painted within (clipped to) the foreground text.
- `border-area`
  - : The background is painted within (clipped to) the area painted by the border, taking [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) and [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) into account but ignoring any transparency introduced by [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md).

## Description

The background is always drawn behind the border, so `background-clip: border-box` has a visual effect only when the border is partially opaque or has transparent or partially opaque regions. Also, the `background-clip: text` property has little to no visual effect if the text is fully or partially opaque.

> [!NOTE]
> Because the [root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) has a different background painting area, the `background-clip` property has no effect when specified on it. See "[The backgrounds of special elements.](https://drafts.csswg.org/css-backgrounds-3/#special-backgrounds)"

> [!NOTE]
> For documents whose [root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) is an HTML element: if the computed value of [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) on the root element is `none` and its [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is `transparent`, user agents must instead propagate the computed values of the `background` properties from that element's first HTML [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) child element. The used values of that `<body>` element's `background` properties are their initial values, and the propagated values are treated as if they were specified on the root element. It is recommended that authors of HTML documents specify the canvas background for the `<body>` element rather than the HTML element.

## Accessibility

When using `background-clip: text`, check that the contrast ratio between the background color and the color of the text placed over it is high enough that people experiencing low vision conditions will be able to read the content of the page.

If the background image does not load, this could also lead to the text becoming unreadable. Add a fallback [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) to prevent this from happening, and test without the image.

Consider using feature queries with [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) to test for support of `background-clip: text` and provide an accessible alternative where it is not supported.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

## Examples

### HTML

```html
<p class="border-box">The background extends behind the border.</p>
<p class="padding-box">
  The background extends to the inside edge of the border.
</p>
<p class="content-box">
  The background extends only to the edge of the content box.
</p>
<p class="text">The background is clipped to the foreground text.</p>
<p class="border-area">
  The background is clipped to the area painted by the border.
</p>
```

### CSS

```css
p {
  border: 0.8em darkviolet;
  border-style: dotted double;
  margin: 1em 0;
  padding: 1.4em;
  background: linear-gradient(60deg, red, yellow, red, yellow, red);
  font: 900 1.2em sans-serif;
  text-decoration: underline;
}

.border-box {
  background-clip: border-box;
}
.padding-box {
  background-clip: padding-box;
}
.content-box {
  background-clip: content-box;
}

.text {
  background-clip: text;
  color: rgb(0 0 0 / 20%);
}

.border-area {
  background-clip: border-area;
  border-color: transparent;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)

## See also

- The [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property creates a clipping region that defines what part of an _entire element_ should be displayed.
- Background properties: [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
