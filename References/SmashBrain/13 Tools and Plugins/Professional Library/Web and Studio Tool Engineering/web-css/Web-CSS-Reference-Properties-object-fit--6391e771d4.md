---
title: MDN — `object-fit` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5892419078f9352f3521817b45a123afccd0024a5c54e56733e6076bc794d19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — `object-fit` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [`background-size` CSS property](Web-CSS-Reference-Properties-background-size--f011659a8f.md) · [`image-orientation` CSS property](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md) · [`image-rendering` CSS property](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md) · [`image-resolution` CSS property](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/object-fit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/object-fit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.object-fit`

## Reference text

The **`object-fit`** [CSS](Web-CSS--2f6ea8623d.md) property sets how the content of a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements), such as an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), should be resized to fit its container.

> [!NOTE]
> The `object-fit` property has no effect on [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), and [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe) elements.

You can alter the alignment of the replaced element's content object within the element's box using the [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md) property.

[MDN InteractiveExample — CSS Demo: object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

```css interactive-example-choice
object-fit: fill;
```

```css interactive-example-choice
object-fit: contain;
```

```css interactive-example-choice
object-fit: cover;
```

```css interactive-example-choice
object-fit: none;
```

```css interactive-example-choice
object-fit: scale-down;
```

```html interactive-example
<section id="default-example">
  <img
    class="transition-all"
    id="example-element"
    src="/shared-assets/images/examples/plumeria-146x200.jpg" />
</section>
```

```css interactive-example
#example-element {
  height: 100%;
  width: 100%;
  border: 2px dotted #888888;
}
```

## Syntax

```css
object-fit: contain;
object-fit: cover;
object-fit: fill;
object-fit: none;
object-fit: scale-down;

/* Global values */
object-fit: inherit;
object-fit: initial;
object-fit: revert;
object-fit: revert-layer;
object-fit: unset;
```

### Values

This property is specified as one of the following keyword values:

- `contain`
  - : The replaced content is scaled to maintain its [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) while fitting within the element's content box. The entire object is made to fill the box, while preserving its aspect ratio, so the object will be ["letterboxed"](https://en.wikipedia.org/wiki/Letterboxing_(filming)) or ["pillarboxed"](https://en.wikipedia.org/wiki/Pillarbox) if its aspect ratio does not match the aspect ratio of the box.
- `cover`
  - : The replaced content is sized to maintain its aspect ratio while filling the element's entire content box. If the object's aspect ratio does not match the aspect ratio of its box, then the object will be clipped to fit.
- `fill`
  - : The replaced content is sized to fill the element's content box. This is the [initial](Web-CSS-Reference-Values-initial--d348bd4396.md) value. The entire object will completely fill the box. If the object's [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) does not match the aspect ratio of its box, then the object will be stretched to fit.
- `none`
  - : The replaced content is not resized.
- `scale-down`
  - : The content is sized as if `none` or `contain` were specified, whichever would result in a smaller concrete object size.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

## Examples

### Setting object-fit for an image

#### HTML

```html
<section>
  <h2>object-fit: fill</h2>
  <img class="fill" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <img class="fill narrow" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <h2>object-fit: contain</h2>
  <img class="contain" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <img class="contain narrow" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <h2>object-fit: cover</h2>
  <img class="cover" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <img class="cover narrow" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <h2>object-fit: none</h2>
  <img class="none" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <img class="none narrow" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <h2>object-fit: scale-down</h2>
  <img class="scale-down" src="mdn_logo_only_color.png" alt="MDN Logo" />

  <img class="scale-down narrow" src="mdn_logo_only_color.png" alt="MDN Logo" />
</section>
```

#### CSS

```css
h2 {
  font-family: "Courier New", monospace;
  font-size: 1em;
  margin: 1em 0 0.3em;
}

img {
  width: 150px;
  height: 100px;
  border: 1px solid black;
  margin: 10px 0;
}

.narrow {
  width: 100px;
  height: 150px;
}

.fill {
  object-fit: fill;
}

.contain {
  object-fit: contain;
}

.cover {
  object-fit: cover;
}

.none {
  object-fit: none;
}

.scale-down {
  object-fit: scale-down;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)

## See also

- Other image-related CSS properties: [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md), [image-orientation](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md), [image-rendering](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md), [image-resolution](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md).
- [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
