---
title: MDN — `object-position` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 630d599f1dff70b037a26985f703f4d6138e96deae71db330c812690714ac326
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — `object-position` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`image-orientation` CSS property](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md) · [`image-rendering` CSS property](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md) · [`image-resolution` CSS property](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) · [`object-fit` CSS property](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/object-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/object-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.object-position`

## Reference text

The **`object-position`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the alignment of the selected [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements)'s contents within the element's box. Areas of the box which aren't covered by the replaced element's object will show the element's background.

You can adjust how the replaced element's object's intrinsic size (that is, its natural size) is adjusted to fit within the element's box using the [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property.

[MDN InteractiveExample — CSS Demo: object-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

```css interactive-example-choice
object-position: 50% 50%;
```

```css interactive-example-choice
object-position: right top;
```

```css interactive-example-choice
object-position: left bottom;
```

```css interactive-example-choice
object-position: 250px 125px;
```

```html interactive-example
<section id="default-example">
  <img
    class="transition-all"
    id="example-element"
    src="/shared-assets/images/examples/moon.jpg" />
</section>
```

```css interactive-example
#example-element {
  height: 250px;
  width: 250px;
  object-fit: none;
  border: 1px solid red;
}
```

## Syntax

```css
/* Keyword values */
object-position: top;
object-position: bottom;
object-position: left;
object-position: right;
object-position: center;

/* <percentage> values */
object-position: 25% 75%;

/* <length> values */
object-position: 0 0;
object-position: 1cm 2cm;
object-position: 10ch 8em;

/* Edge offsets values */
object-position: bottom 10px right 20px;
object-position: right 3em bottom 10px;
object-position: top 0 right 10px;

/* Global values */
object-position: inherit;
object-position: initial;
object-position: revert;
object-position: revert-layer;
object-position: unset;
```

### Values

- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
  - : From one to four values that define the 2D position of the element. Relative or absolute offsets can be used.

> [!NOTE]
> The position can be set so that the replaced element is drawn outside its box.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

## Examples

### Positioning image content

#### HTML

Here we see HTML that includes two [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements, each displaying the MDN logo.

```html
<img id="object-position-1" src="mdn.svg" alt="MDN Logo" />
<img id="object-position-2" src="mdn.svg" alt="MDN Logo" />
```

#### CSS

The CSS includes default styling for the `<img>` element itself, as well as separate styles for each of the two images.

```css
img {
  width: 300px;
  height: 250px;
  border: 1px solid black;
  background-color: silver;
  margin-right: 1em;
  object-fit: none;
}

#object-position-1 {
  object-position: 10px;
}

#object-position-2 {
  object-position: 100% 10%;
}
```

The first image is positioned with its left edge inset 10 pixels from the left edge of the element's box. The second image is positioned with its right edge flush against the right edge of the element's box and is located 10% of the way down the height of the element's box.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)

## See also

- Other image-related CSS properties: [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md), [image-orientation](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md), [image-rendering](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md), [image-resolution](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md).
