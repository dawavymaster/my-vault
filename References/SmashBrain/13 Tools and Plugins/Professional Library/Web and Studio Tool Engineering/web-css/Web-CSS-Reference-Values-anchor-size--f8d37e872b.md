---
title: MDN — `anchor-size()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: deabe479cc073783777369e6f31d1b5996c89c8f678124bfbab1b2ee6940677a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1371
---

# MDN — `anchor-size()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`anchor-name` CSS property](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/anchor-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/anchor-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.anchor-size`

## Reference text

The **`anchor-size()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) enables setting anchor-positioned element's [size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md), [position](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md), and [margins](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) relative to the dimensions of anchor elements. It returns the `<length>` of a specified side of the target anchor element. `anchor-size()` is only valid when used within the value of anchor-positioned elements' [sizing, inset, and margin properties](#properties_that_accept_anchor-size_function_values).

For detailed information on anchor features and usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide.

## Syntax

```css
/* without parameters */
anchor-size()

/* anchor size parameter */
anchor-size(width);
anchor-size(block);
anchor-size(self-inline);

/* anchor-name and anchor-side */
width: anchor-size(--my-anchor width);
block-size: anchor-size(--my-anchor block);

/* sizing relative to named anchor's side with fallback */
width: anchor-size(--my-anchor width, 50%);
block-size: anchor-size(--my-anchor block, 200px);

/* positioning relative to anchor side */
left: anchor-size(width);
inset-inline-end: anchor-size(--my-anchor height, 100px);

/* setting margin relative to anchor side */
margin-left: calc(anchor-size(width) / 4);
margin-block-start: anchor-size(--my-anchor self-block, 20px);
```

### Parameters

The `anchor-size()` function's syntax is as follows:

```plain
anchor-size(<anchor-name> <anchor-size>, <length-percentage>)
```

The parameters are:

- `<anchor-name>` *[optional]*
  - : The [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) property value of an anchor element you want to set the element's size, position, or margins relative to. This is a `<dashed-ident>` value. If omitted, the element's default anchor is used.

    > [!NOTE]
    > Specifying an `<anchor-name>` inside an `anchor-size()` function neither associates nor tethers an element to an anchor; it only defines which anchor the element's property values should be set relative to.

- `<anchor-size>` *[optional]*
  - : Specifies the dimension of the anchor element that the positioned element's property values will be set relative to. Valid values include:
    - `width`
      - : The width of the anchor element.

    - `height`
      - : The height of the anchor element.

    - `block`
      - : The length of the anchor element's [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) in the block direction.

    - `inline`
      - : The length of the anchor element's containing block in the inline direction.

    - `self-block`
      - : The length of the anchor element in the block direction.

    - `self-inline`
      - : The length of the anchor element in the inline direction.

    > [!NOTE]
    > If this parameter is omitted, the dimension defaults to the `<anchor-size>` keyterm that matches the axis of the property in which the function is included. For example, `width: anchor-size();` is equivalent to `width: anchor-size(width);`.

- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) *[optional]*
  - : Specifies the size to use as a fallback value if the element is not absolutely or fixed positioned, or the anchor element doesn't exist. If this parameter is omitted in a case when the fallback would otherwise be used, the declaration is invalid.

> [!NOTE]
> The anchor dimension you set the positioned element's property values relative to does not have to be along the same axis as the sizing value being set. For example, `width: anchor-size(height)` is valid.

### Return value

Returns a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.

## Description

The `anchor-size()` function enables a positioned element's sizing, position, and margin values to be expressed in terms of an anchor element's dimensions; it returns a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value representing the dimension of a specific anchor element the positioned element's property values are set relative to. It is a valid value for [sizing, inset, and margin properties](#properties_that_accept_anchor-size_function_values) set on anchor-positioned elements.

The length returned is the vertical or horizontal size of an anchor element or its containing block. The dimension used is defined by the `<anchor-size>` parameter. If that parameter is omitted, the dimension used will match the axis of the sizing, position, or margin property is it set on. So for example:

- `width: anchor-size()` is equivalent to `width: anchor-size(width)`.
- `top: anchor-size()` is equivalent to `top: anchor-size(height)`.
- `margin-inline-end: anchor-size()` is equivalent to `margin-inline-end: anchor-size(self-inline)`. `margin-inline-end: anchor-size()` is also equivalent to `margin-inline-end: anchor-size(width)` in horizontal writing modes, or `margin-inline-end: anchor-size(height)` in vertical writing modes.

The anchor element used as the basis for the dimension length is the element with the `anchor-name` specified in the `<anchor-name>` parameter. If more than one element has the same anchor name, the last element with that anchor name in the DOM order is used.

If no `<anchor-name>` parameter is included in the function call, the element's **default anchor**, referenced in its [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property, or associated with the element via the [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) HTML attribute, is used.

If an `<anchor-name>` parameter is included and there are no elements matching that anchor name, the fallback value is used. If no fallback was included, the declaration is ignored. For example, if `width: anchor-size(--foo width, 50px); height: anchor-size(--foo width);` were specified on the positioned element but no anchor named `--foo` exists in the DOM, the `width` would be `50px` and the `height` declaration would have no effect.

If an element has sizing, position, or margin properties with `anchor-size()` values set on them, but it is not an anchor-positioned element (it does not have its [position](Web-CSS-Reference-Properties-position--eb23718820.md) property set to `absolute` or `fixed` or does not have an anchor associated with it via its `position-anchor` property), the fallback value will be used if one is available. If no fallback is available, the declaration is ignored.

For example, if `width: anchor-size(width, 50px);` were specified on the positioned element but no anchor was associated with it, the fallback value would be used, so `width` would get a computed value of `50px`.

For detailed information on anchor features and usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide.

### Properties that accept `anchor-size()` function values

The properties that accept an `anchor-size()` function as a value include:

- Sizing properties:
  - [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
  - [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
  - [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
  - [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
  - [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
  - [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
  - [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
  - [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
  - [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
  - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
  - [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
  - [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
- Inset properties:
  - [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
  - [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)
  - [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
  - [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)
  - [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
  - [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) shorthand
  - [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)
  - [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)
  - [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) shorthand
  - [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
  - [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)
- Margin properties:
  - [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand
  - [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)
  - [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
  - [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)
  - [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)
  - [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) shorthand
  - [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)
  - [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)
  - [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) shorthand
  - [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
  - [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)

### Using `anchor-size()` inside `calc()`

The most common `anchor-size()` functions you'll use will just refer to a dimension of the default anchor. Alternative, include the `anchor-size()` function inside a [calc](Web-CSS-Reference-Values-calc--245cca13e0.md) function to modify the size applied to the positioned element.

For example, this rule sizes the positioned element's width equal to the default anchor element's width:

```css
.positionedElem {
  width: anchor-size(width);
}
```

This rule sizes the positioned element's inline size to 4 times the anchor element's inline size, with the multiplication being done inside a [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function:

```css
.positionedElem {
  inline-size: calc(anchor-size(self-inline) * 4);
}
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size)

## Examples

### Basic `anchor-size()` usage

This example shows two elements positioned relative to an anchor and sized using `anchor-size()` functions.

#### HTML

We specify three [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, one `anchor` element and the two `infobox` elements we'll position relative to the anchor. We also include filler text to make the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) tall enough to require scrolling, but this has been hidden for the sake of brevity.

```html hidden
<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>

<p>
  Nisi quis eleifend quam adipiscing vitae proin sagittis nisl rhoncus. In arcu
  cursus euismod quis viverra nibh cras pulvinar. Vulputate ut pharetra sit amet
  aliquam.
</p>
```

```html
<div class="anchor">⚓︎</div>

<div class="infobox" id="infobox1">
  <p>This is the first infobox.</p>
</div>

<div class="infobox" id="infobox2">
  <p>This is the second infobox.</p>
</div>
```

```html hidden
<p>
  Malesuada nunc vel risus commodo viverra maecenas accumsan lacus. Vel elit
  scelerisque mauris pellentesque pulvinar pellentesque habitant morbi
  tristique. Porta lorem mollis aliquam ut porttitor. Turpis cursus in hac
  habitasse platea dictumst quisque. Dolor sit amet consectetur adipiscing elit.
  Ornare lectus sit amet est placerat. Nulla aliquet porttitor lacus luctus
  accumsan.
</p>
```

#### CSS

We declare the `anchor` `<div>` as an anchor element by giving it an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md). The positioned elements, with their [position](Web-CSS-Reference-Properties-position--eb23718820.md) properties set to `fixed`, are associated with the anchor element via their [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) properties. We also set absolute [height](Web-CSS-Reference-Properties-height--40f535d07f.md) and [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) dimensions on the anchor to provide a reference point when checking the positioned element dimensions, for example, with browser developer tools:

```css hidden
.anchor {
  font-size: 2rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  text-align: center;
  align-content: center;
  outline: 1px solid black;
}

body {
  width: 80%;
  margin: 0 auto;
}

.infobox {
  align-content: center;
  color: darkblue;
  background-color: azure;
  outline: 1px solid #dddddd;
  font-size: 1rem;
  text-align: center;
}
```

```css
.anchor {
  anchor-name: --my-anchor;
  width: 100px;
  height: 50px;
}

.infobox {
  position-anchor: --my-anchor;
  position: fixed;
}
```

We set some distinct property values on the positioned elements:

- The positioned elements are tethered to the anchor with different [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) values that position the elements in different places around the anchor element.
- The [height](Web-CSS-Reference-Properties-height--40f535d07f.md) of the first infobox is set to the same height as the anchor element: `anchor-size(height)` returns the anchor element's height. The element's [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) is set to double the anchor element's width using the `anchor-size()` function within a [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function: `anchor-size(width)` retrieves the anchor element's width, which is then multiplied by two.
- The [height](Web-CSS-Reference-Properties-height--40f535d07f.md) of the second infobox is set to 80% of the anchor element's height, using a similar technique.
- Margin values are included to provide some separation from the anchor element.

```css
#infobox1 {
  position-area: right;
  height: anchor-size(height);
  width: calc(anchor-size(width) * 2);
  margin-left: 5px;
}

#infobox2 {
  position-area: top span-right;
  height: calc(anchor-size(height) / 1.25);
  margin-bottom: 5px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size)

Use your browser tools to inspect the anchor-positioned elements. The first infobox will be `50px` tall and `200px` wide, while the second infobox will be `40px` tall, with the `width` defaulting to [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content).

### Position and margin example

See [`anchor-size()` position and margin example](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/anchor-size)

## See also

- [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)
- [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
