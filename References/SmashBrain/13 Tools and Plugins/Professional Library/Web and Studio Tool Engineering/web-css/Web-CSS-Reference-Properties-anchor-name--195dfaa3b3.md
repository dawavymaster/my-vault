---
title: MDN — `anchor-name` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9cee585cd27062bd2ffa7af489abdd13ca24e6745cc40bebde4d65037cde85c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1018
---

# MDN — `anchor-name` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`align-self` CSS property](Web-CSS-Reference-Properties-align-self--da11feb303.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/anchor-name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/anchor-name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.anchor-name`

## Reference text

The **`anchor-name`** [CSS](Web-CSS--2f6ea8623d.md) property enables defining an element as an **anchor element** by giving it one or more identifying **anchor names**. Each name can then be set as the value of a positioned element's [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property to associate it with the anchor.

## Syntax

```css
/* Single values */
anchor-name: none;
anchor-name: --name;

/* Multiple values */
anchor-name: --name, --another-name;

/* Global values */
anchor-name: inherit;
anchor-name: initial;
anchor-name: revert;
anchor-name: revert-layer;
anchor-name: unset;
```

### Values

This property is specified as a single value from the following list:

- `none`
  - : The default value. Setting `anchor-name: none` on an element means that it is not defined as an anchor element. If the element was previously defined as an anchor and associated with a positioned element, setting `anchor-name: none` disassociates the two.

- [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
  - : One or more comma-separated arbitrary custom identifiers defining the name or names of the anchor, which can then be referenced in a [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property.

## Description

To position an element relative to an anchor element, the positioned element requires three features: an association, a position, and a location. The `anchor-name` and [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) properties provide an explicit association.

The anchor element accepts one or more `<dashed-ident>` anchor names set on it via the `anchor-name` property. When one of those names is then set as the value of the `position-anchor` property of an element that has its [position](Web-CSS-Reference-Properties-position--eb23718820.md) set to `absolute` or `fixed`, the two elements are associated. The two elements become tethered by setting a location on the associated element relative to the anchor, making it an "anchor-positioned" element.

If multiple anchor elements have the same anchor name set on them, and that name is referenced by the `position-anchor` property value of a positioned element, that positioned element will be associated with the last anchor element with that anchor name in the source order.

Anchor positioning changes the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) of anchor-positioned elements, making its `position` relative to its anchor rather than to the nearest positioned ancestor element.

To tether and place a positioned element in a specific location relative to an anchor element, an anchor positioning feature is needed, such as the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function (set within an [inset property's](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) value) or the [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) property.

You cannot associate a positioned element with an anchor element if the anchor is hidden, such as with [display: none](https://developer.mozilla.org/en-US/docs/Web/CSS/display) or [visibility: hidden](Web-CSS-Reference-Properties-visibility--1a31c14c53.md), or if the anchor is part of the [skipped contents](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) of another element due to it having [content-visibility: hidden](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) set on it.

The `anchor-name` property is supported on all elements that generate a principal box. This means that [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), including generated content created using [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](Web-CSS-Reference-Selectors--after--632edf527e.md), and UI features like the [`range` input](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) thumb ([::-webkit-slider-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-slider-thumb)) can be anchor elements. Pseudo elements are implicitly anchored to the same element as the pseudo-element's originating element, unless otherwise specified.

For more information on anchor features and usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

## Examples

### Basic usage

This example tethers a positioned element to an anchor, positioning the element to the right of the anchor.

#### HTML

We specify two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements; an anchor element with a class of `anchor` and a positioned element with a class of `infobox`.

We also include some filler text around the two `<div>`s to make the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) taller so that it will scroll.

```html
<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor
  incididunt ut labore et dolore magna aliqua. Dui nunc mattis enim ut tellus
  elementum sagittis vitae et.
</p>

<div class="anchor">⚓︎</div>

<div class="infobox">
  <p>This is an information box.</p>
</div>

<p>
  Nisi quis eleifend quam adipiscing vitae proin sagittis nisl rhoncus. In arcu
  cursus euismod quis viverra nibh cras pulvinar. Vulputate ut pharetra sit amet
  aliquam.
</p>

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

We first declare the `anchor` `<div>` as an anchor element by setting an anchor name on it via the `anchor-name` property:

```css hidden
body {
  width: 50%;
  margin: 0 auto;
}

.anchor {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  width: fit-content;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}
```

```css
.anchor {
  anchor-name: --my-anchor;
}
```

We associate the second `<div>` with the anchor element by setting its anchor name as the value of the positioned element's [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property. We then set the positioned element's:

- [position](Web-CSS-Reference-Properties-position--eb23718820.md) property to `fixed`, converting it to an _anchor-positioned element_ so it can be positioned relative to the anchor's position on the page.
- [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) and [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) properties to [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) functions with values of `right` and `top` respectively. This positions the infobox's left edge flush to the right edge of its anchor, and its top edge relative to the top edge of its anchor.
- [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) to `10px`, creating space between the anchor positioned element and its anchor.

```css hidden
.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
}
```

```css
.infobox {
  position-anchor: --my-anchor;
  position: fixed;
  left: anchor(right);
  top: anchor(top);
  margin-left: 10px;
}
```

#### Result

Scroll the page to see how the infobox is positioned relative to the anchor. As the anchor scrolls upwards, the positioned element moves along with it.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

### Multiple positioned elements

This example demonstrates how you can associate multiple positioned elements with one anchor.

#### HTML

The HTML is the same as for the previous example, except this time we have multiple positioned element `<div>`s with different [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)s to identify them.

```html
<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor
  incididunt ut labore et dolore magna aliqua. Dui nunc mattis enim ut tellus
  elementum sagittis vitae et.
</p>

<div class="anchor">⚓︎</div>

<div class="infobox" id="infobox1">
  <p>This is an information box.</p>
</div>

<div class="infobox" id="infobox2">
  <p>This is another information box.</p>
</div>

<p>
  Nisi quis eleifend quam adipiscing vitae proin sagittis nisl rhoncus. In arcu
  cursus euismod quis viverra nibh cras pulvinar. Vulputate ut pharetra sit amet
  aliquam.
</p>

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

We declare the `anchor` `<div>` as an anchor element using the `anchor-name` property, giving it an anchor name as before.

```css hidden
body {
  width: 50%;
  margin: 0 auto;
}

.anchor {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  width: fit-content;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}
```

```css
.anchor {
  anchor-name: --my-anchor;
}
```

Each of the two positioned elements are associated with the anchor element by setting its anchor name as the positioned element's [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property value. Both are also given `fixed` positioning, making them **anchor positioned elements**. The positioned elements are then positioned in different places relative to the anchor using a combination of inset properties as seen above and [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) / [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) properties with a value of `anchor-center`, centrally aligning the infobox to the center of the anchor in the inline/block directions respectively.

```css hidden
.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
}
```

```css
.infobox {
  position-anchor: --my-anchor;
  position: fixed;
}

#infobox1 {
  left: anchor(right);
  align-self: anchor-center;
  margin-left: 10px;
}

#infobox2 {
  bottom: anchor(top);
  justify-self: anchor-center;
  margin-bottom: 15px;
}
```

#### Result

Scroll the page to see how both of the infoboxes are tethered to the anchor.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

### Multiple anchor names

This example demonstrates how an anchor element can have more than one anchor name.

#### HTML

The HTML is the same as for the previous example.

```html hidden
<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor
  incididunt ut labore et dolore magna aliqua. Dui nunc mattis enim ut tellus
  elementum sagittis vitae et.
</p>

<div class="anchor">⚓︎</div>

<div class="infobox" id="infobox1">
  <p>This is an information box.</p>
</div>

<div class="infobox" id="infobox2">
  <p>This is another information box.</p>
</div>

<p>
  Nisi quis eleifend quam adipiscing vitae proin sagittis nisl rhoncus. In arcu
  cursus euismod quis viverra nibh cras pulvinar. Vulputate ut pharetra sit amet
  aliquam.
</p>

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

The CSS is the same as the previous example too, except we include two comma-separated names in the target's `anchor-name` property value and each positioned element has a different value for `position-anchor`.

```css hidden
body {
  width: 50%;
  margin: 0 auto;
}

.anchor {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  width: fit-content;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}

.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
}
```

```css
.anchor {
  anchor-name: --anchor1, --anchor2;
}

.infobox {
  position: fixed;
}

#infobox1 {
  position-anchor: --anchor1;
  left: anchor(right);
  align-self: anchor-center;
  margin-left: 10px;
}

#infobox2 {
  position-anchor: --anchor2;
  bottom: anchor(top);
  justify-self: anchor-center;
  margin-bottom: 15px;
}
```

#### Result

Scroll the page to see how both of the infoboxes are tethered to the anchor.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name)

## See also

- [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [anchor-scope](Web-CSS-Reference-Properties-anchor-scope--94aec51262.md)
- HTML [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) attribute
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
