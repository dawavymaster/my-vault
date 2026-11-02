---
title: MDN — Logical properties for margins, borders, and padding
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Margins_borders_padding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 989af8d3ca86bc2f24cfbf9b66077a0d7ec3a4a0102ab720849b1999a17c8f56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 977
---

# MDN — Logical properties for margins, borders, and padding

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`border-block` CSS property](Web-CSS-Reference-Properties-border-block--ef07351146.md) · [`border-block-end` CSS property](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md) · [`border-block-start` CSS property](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md) · [`border-bottom` CSS property](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md) · [`border-bottom-left-radius` CSS property](Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Margins_borders_padding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/margins_borders_padding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/logical_properties_and_values/margins_borders_padding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module defines flow-relative mappings for the various margin, border, and padding properties and their shorthands. In this guide, we take a look at these.

If you look at the [logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module, you may notice the list of module properties is very long. This is mostly because there are four longhand values each for margin, border, and padding side, plus all the shorthand values.

## Mappings for margins, borders, and padding

The module details mappings for each logical value to a physical counterpart. The table below maps these values for when the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) is `horizontal-tb` — with a left to right direction. The inline direction therefore runs horizontally — left to right — and [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start) would be equivalent to [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md).

If you were using a `horizontal-tb` writing mode with a right-to-left text direction then [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start) would be the same as [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md), and in a vertical writing mode it would be the same as using [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md).

| [Logical property](https://developer.mozilla.org/en-US/docs/Glossary/Logical%20properties) | [Physical property](https://developer.mozilla.org/en-US/docs/Glossary/Physical%20properties) |
| ----------------------------------------------------- | -------------------------------------------------------- |
| [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md)                       | [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md)                             |
| [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color)                 | [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)                       |
| [border-block-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-style)                 | [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)                       |
| [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)                 | [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)                       |
| [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)                     | [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md)                                |
| [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color)               | [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color)                          |
| [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)               | [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style)                          |
| [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)               | [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)                          |
| [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)                      | [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md)                              |
| [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color)                | [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color)                        |
| [border-inline-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-style)                | [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)                        |
| [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)                | [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)                        |
| [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md)                    | [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md)                               |
| [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color)              | [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color)                         |
| [border-inline-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-style)              | [border-left-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-style)                         |
| [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)              | [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)                         |
| [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)              | [border-top-left-radius](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md)                    |
| [border-end-start-radius](Web-CSS-Reference-Properties-border-end-start-radius--41bbb667d2.md)                | [border-bottom-left-radius](Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md)                 |
| [border-start-end-radius](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md)                | [border-top-right-radius](Web-CSS-Reference-Properties-border-top-right-radius--6deb0ec616.md)                   |
| [border-end-end-radius](Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md)                  | [border-bottom-right-radius](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md)                |
| [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)                       | [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)                             |
| [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)                     | [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)                                |
| [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)                      | [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)                              |
| [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)                    | [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)                               |
| [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md)                      | [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md)                            |
| [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md)                    | [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md)                               |
| [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)                     | [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md)                             |
| [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md)                   | [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)                              |

There are also some additional shorthands, made possible because we can target both block or both inline edges of the box simultaneously. These shorthands have no physical equivalent.

| Property                           | Purpose                                                                                                                |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)        | Sets [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), and [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) for both block borders. |
| [border-block-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-color)  | Sets `border-color` for both block borders.                                                                            |
| [border-block-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-style)  | Sets `border-style` for both block borders.                                                                            |
| [border-block-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-width)  | Sets `border-width` for both block borders.                                                                            |
| [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md)       | Sets `border-color`, `-style`, and `-width` for both inline borders.                                                   |
| [border-inline-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-color) | Sets `border-color` for both inline borders.                                                                           |
| [border-inline-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-style) | Sets `border-style` for both inline borders.                                                                           |
| [border-inline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-width) | Sets `border-width` for both inline borders.                                                                           |
| [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)        | Sets all the block [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)s.                                                                             |
| [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)       | Sets all the inline `margin`s.                                                                                         |
| [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md)       | Sets the block [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md).                                                                                 |
| [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md)      | Sets the inline `padding`.                                                                                             |

## Margin examples

The mapped margin properties of [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start), [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end), [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start), and [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end) can be used instead of their physical counterparts.

This example has two boxes with different sized margins to each edge. An extra container with a border has been included to make the margin more apparent.

One box uses physical properties and the other logical properties. Try changing the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property to `rtl` to cause the boxes to display in a right-to-left direction; the margins on the first box will stay in the same place, while the margins on the inline dimension of the second box will switch.

Also try changing the `writing-mode` from `horizontal-tb` to `vertical-rl`. Notice how the margins stay in the same place for the first box, but switch around to follow the text direction in the second.

```html live-sample___margin-longhands
<div class="container">
  <div class="inner">
    <div class="physical box">
      margin-top: 5px<br />
      margin-right: 0<br />
      margin-bottom: 2em<br />
      margin-left: 50px
    </div>
  </div>
  <div class="inner">
    <div class="logical box">
      margin-block-start: 5px<br />
      margin-inline-end: 0<br />
      margin-block-end: 2em<br />
      margin-inline-start: 50px
    </div>
  </div>
</div>
```

```css hidden live-sample___margin-longhands
body {
  font: 1.2em / 1.5 sans-serif;
}
.container {
  display: flex;
}
.inner {
  border: 2px dotted grey;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  padding: 10px;
  width: 220px;
  height: 220px;
}
```

```css live-sample___margin-longhands
.box {
  writing-mode: horizontal-tb;
  direction: ltr;
}

.physical {
  margin-top: 5px;
  margin-right: 0;
  margin-bottom: 2em;
  margin-left: 50px;
}

.logical {
  margin-block-start: 5px;
  margin-inline-end: 0;
  margin-block-end: 2em;
  margin-inline-start: 50px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Margins_borders_padding)

### Margin shorthands

There are shorthands available to target either both the inline sides or both the block sides, [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) and [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) respectively. Each accepts two values. The first value will apply to the start of that dimension, the second to the end. If only one value is set, it is applied to both.

In a horizontal writing mode this CSS would apply a `5px` margin to the top of the box and a `10px` margin to the bottom.

```css
.box {
  margin-block: 5px 10px;
}
```

## Padding examples

The mapped padding properties of [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md), [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md), [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md), and [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md) can be used instead of their physical counterparts.

In this example, there are two boxes. One has physical padding properties set and the other uses logical padding properties. With a `writing-mode` of `horizontal-tb`, both boxes should appear the same.

Try changing the `direction` property to `rtl` to cause the boxes to display in a right-to-left direction. The padding on the first box will stay in the same place, whereas the padding on the inline dimension of the second box will switch.

You can also try changing the `writing-mode` from `horizontal-tb` to `vertical-rl`. Again, notice how the padding stays in the same place for the first box, but switches around to follow the text direction in the second.

```html live-sample___padding-longhands
<div class="container">
  <div class="physical box">
    padding-top: 5px<br />
    padding-right: 0<br />
    padding-bottom: 2em<br />
    padding-left: 50px
  </div>

  <div class="logical box">
    padding-block-start: 5px<br />
    padding-inline-end: 0<br />
    padding-block-end: 2em<br />
    padding-inline-start: 50px
  </div>
</div>
```

```css hidden live-sample___padding-longhands
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  display: flex;
}
.box {
  border: 2px solid rgb(96 139 168);
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  margin: 10px;
  width: 220px;
  height: 220px;
}
```

```css live-sample___padding-longhands
.box {
  writing-mode: horizontal-tb;
  direction: ltr;
}

.physical {
  padding-top: 5px;
  padding-right: 0;
  padding-bottom: 2em;
  padding-left: 50px;
}

.logical {
  padding-block-start: 5px;
  padding-inline-end: 0;
  padding-block-end: 2em;
  padding-inline-start: 50px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Margins_borders_padding)

### Padding shorthands

As with margin, there are two-value shorthands for padding — [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md) and [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md) — which allow you to set the padding of the two inline, and two block dimensions, respectively.

In a horizontal `writing-mode`, this CSS would apply `5px` of padding to the top of the box and `10px` of padding to the bottom:

```css
.box {
  padding-block: 5px 10px;
}
```

## Border examples

The border properties are the main reason that this module seems to have so many properties, as it provides longhand logical properties for the color, width, and style of the border on each side of a box, along with the shorthand to set all three at once for each side. As with margin and padding, there is a mapped version of each physical property.

The demo below uses some longhands and three shorthand values. As with the other demos, try changing the `direction` property to `rtl` to cause the boxes to display in a right-to-left direction, or changing the `writing-mode` from `horizontal-tb` to `vertical-rl`.

```html live-sample___border-longhands
<div class="container">
  <div class="physical box">Borders using physical properties.</div>
  <div class="logical box">Borders using logical properties.</div>
</div>
```

```css hidden live-sample___border-longhands
body {
  font: 1.2em / 1.5 sans-serif;
}

.container {
  display: flex;
}
.box {
  border-radius: 5px;
  background-color: rgb(96 139 168 / 0.2);
  margin: 10px;
  width: 220px;
  height: 220px;
}
```

```css live-sample___border-longhands
.box {
  writing-mode: horizontal-tb;
  direction: ltr;
}

.physical {
  border-top: 2px solid hotpink;
  border-right-style: dotted;
  border-right-color: goldenrod;
  border-right-width: 5px;
  border-bottom: 4px double black;
  border-left: none;
}

.logical {
  border-block-start: 2px solid hotpink;
  border-inline-end-style: dotted;
  border-inline-end-color: goldenrod;
  border-inline-end-width: 5px;
  border-block-end: 4px double black;
  border-inline-start: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values/Margins_borders_padding)

### Border shorthands

There are two-value shorthands to set the width, style, and color of the block or inline dimension, and shorthands to set all three values in the block or inline dimension. The below code, in a horizontal writing mode, would give you a `2px green solid` border on the top and bottom of the box, and a `4px dotted purple` border on the left and right.

```css
.box {
  border-block: 2px solid green;
  border-inline-width: 4px;
  border-inline-style: dotted;
  border-inline-color: rebeccapurple;
}
```

### Flow relative border-radius properties

The module has flow-relative equivalents for the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) longhands. The below example, in a horizontal `writing-mode`, would set the top-right border radius to `1em`, the bottom-right to `0`, the bottom-left to `20px` and the top-left to `40px`.

```css
.box {
  border-end-start-radius: 1em;
  border-end-end-radius: 0;
  border-start-end-radius: 20px;
  border-start-start-radius: 40px;
}
```

## Indicating logical values for the 4-value shorthand syntax

The specification makes a suggestion for the four-value shorthands such as the `margin` property, however the final decision on how this should be indicated is as yet unresolved, and is discussed in [this issue](https://github.com/w3c/csswg-drafts/issues/1282).

Using any four-value shorthand such as `margin`, `padding`, or `border` will currently use the physical versions, so if following the flow of the document is important, use the longhand properties for the time being.
