---
title: MDN — `max-block-size` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 475dde27995811940ee6bc31e73e03cf352b896f3411b6ef0901f5d81795657b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 624
---

# MDN — `max-block-size` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`max-height` CSS property](Web-CSS-Reference-Properties-max-height--465bc59496.md) · [`max-width` CSS property](Web-CSS-Reference-Properties-max-width--b49537626f.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/max-block-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/max-block-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.max-block-size`

## Reference text

The **`max-block-size`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the maximum size of an element in the direction opposite that of the writing direction as specified by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md). That is, if the writing direction is horizontal, then `max-block-size` is equivalent to [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md); if the writing direction is vertical, `max-block-size` is the same as [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md).

The other dimension's maximum length is specified using the [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size) property.

This is useful because the `max-width` is always used for horizontal sizes and `max-height` is always used for vertical sizes, and if you need to set lengths based on the size of your text content, you need to be able to do so with the writing direction in mind.

Any time you would normally use `max-height` or `max-width`, you should instead use `max-block-size` to set the maximum "height" of the content (even though this may not be a vertical value) and `max-inline-size` to set the maximum "width" of the content (although this may instead be vertical rather than horizontal). See [`writing-mode` examples](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), which show the different writing modes in action.

[MDN InteractiveExample — CSS Demo: max-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

```css interactive-example-choice
max-block-size: 150px;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
max-block-size: 150px;
writing-mode: vertical-rl;
```

```css interactive-example-choice
max-block-size: 20px;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
max-block-size: 75%;
writing-mode: vertical-lr;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box where you can change the maximum block size. <br />This will
    limit the size in the block dimension, potentially causing an overflow.
  </div>
</section>
```

```css interactive-example
#example-element {
  display: flex;
  flex-direction: column;
  background-color: #5b6dcd;
  justify-content: center;
  color: white;
}
```

## Syntax

```css
/* <length> values */
max-block-size: 300px;
max-block-size: 25em;
max-block-size: anchor-size(--my-anchor self-inline, 250px);
max-block-size: calc(anchor-size(width) / 2);

/* <percentage> values */
max-block-size: 75%;

/* Keyword values */
max-block-size: none;
max-block-size: max-content;
max-block-size: min-content;
max-block-size: fit-content;
max-block-size: fit-content(20em);

/* Global values */
max-block-size: inherit;
max-block-size: initial;
max-block-size: revert;
max-block-size: revert-layer;
max-block-size: unset;
```

### Values

The `max-block-size` property's value can be any value that's legal for the [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md) properties:

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Defines the `max-block-size` as an absolute value.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Defines the `max-block-size` as a percentage of the containing block's size in block axis.
- `none`
  - : No limit on the size of the box.
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : The intrinsic preferred `max-block-size`.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : The intrinsic minimum `max-block-size`.
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
  - : Use the available space, but not more than [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/max-content), i.e., `min(max-content, max(min-content, stretch))`.
- [`fit-content(<length-percentage>)`](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Uses the `fit-content` formula with the available space replaced by the specified argument, i.e., `min(max-content, max(min-content, argument))`.

### How writing-mode affects directionality

The values of `writing-mode` affect the mapping of `max-block-size` to `max-width` or `max-height` as follows:

| Values of `writing-mode`                                                  | `max-block-size` is equivalent to |
| ------------------------------------------------------------------------- | --------------------------------- |
| `horizontal-tb`, `lr`, `lr-tb`, `rl`, `rb`, `rb-rl`                       | [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)         |
| `vertical-rl`, `vertical-lr`, `sideways-rl`, `sideways-lr`, `tb`, `tb-rl` | [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)          |

> [!NOTE]
> The `writing-mode` values `sideways-lr` and `sideways-rl` were removed from the CSS Writing Modes Level 3 specification late in its design process. They may be restored in Level 4.

> [!NOTE]
> The writing modes `lr`, `lr-tb`, `rl`, `rb`, and `rb-tl` are no longer allowed in [HTML](../glossary/Glossary-HTML--e5274ed210.md) contexts; they may only be used in [SVG](../glossary/Glossary-SVG--c3ad06a176.md) 1.x contexts.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

## Examples

### Setting max-block-size with horizontal and vertical text

In this example, the same text (the opening sentences from [Herman Melville's](https://en.wikipedia.org/wiki/Herman_Melville) novel _[Moby-Dick](https://en.wikipedia.org/wiki/Moby-Dick)_) is presented in both the `horizontal-tb` and `vertical-rl` writing modes.

Everything else about the two boxes is identical, including the values used for `max-block-size`.

#### HTML

The HTML establishes the two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) blocks that will be presented with their [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) set using the classes `horizontal` or `vertical`. Both boxes share the `standard-box` class, which establishes coloring, padding, and their respective values of `max-block-size`.

```html
<p>Writing mode <code>horizontal-tb</code> (the default):</p>
<div class="standard-box horizontal">
  Call me Ishmael. Some years ago—never mind how long precisely—having little or
  no money in my purse, and nothing particular to interest me on shore, I
  thought I would sail about a little and see the watery part of the world. It
  is a way I have of driving off the spleen and regulating the circulation.
</div>

<p>Writing mode <code>vertical-rl</code>:</p>
<div class="standard-box vertical">
  Call me Ishmael. Some years ago—never mind how long precisely—having little or
  no money in my purse, and nothing particular to interest me on shore, I
  thought I would sail about a little and see the watery part of the world. It
  is a way I have of driving off the spleen and regulating the circulation.
</div>
```

#### CSS

The CSS defines three classes. The first, `standard-box`, is applied to both boxes, as seen above. It provides standard styling including the minimum and maximum block sizes, font size, and so forth.

After that come the classes `horizontal` and `vertical`, which add the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property to the box, with the value set to `horizontal-tb` or `vertical-rl` depending on which class is used.

```css
.standard-box {
  padding: 4px;
  background-color: #abcdef;
  color: black;
  font:
    16px "Open Sans",
    "Helvetica",
    "Arial",
    sans-serif;
  max-block-size: 160px;
  min-block-size: 100px;
}

.horizontal {
  writing-mode: horizontal-tb;
}

.vertical {
  writing-mode: vertical-rl;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-block-size)

## See also

- The mapped physical properties: [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- Setting the other direction's maximum size: [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)
