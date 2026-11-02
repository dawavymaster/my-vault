---
title: MDN — `position-try` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2d0c994737e57a19bcd5c97479c1e7d4f929a7dd58ceabfe7dee2539e99857f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 515
---

# MDN — `position-try` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`@position-try` CSS at-rule](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-try/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-try/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.position-try`

## Reference text

The **`position-try`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property corresponds to the [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md) and [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) properties.

## Constituent properties

This property is a shorthand for the following CSS properties:

- [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)

## Syntax

```css
/* position-try-fallbacks only */
position-try: normal flip-block;
position-try: top;
position-try: --custom-try-option;
position-try: flip-block flip-inline;
position-try: top, right, bottom;
position-try: --custom-try-option1, --custom-try-option2;
position-try:
  normal flip-block,
  right,
  --custom-try-option;

/* position-try-order and position-try-fallbacks */
position-try: normal none;
position-try:
  most-width --custom-try-option1,
  --custom-try-option2;
position-try:
  most-height flip-block,
  right,
  --custom-try-option;

/* Global values */
position-try: inherit;
position-try: initial;
position-try: revert;
position-try: revert-layer;
position-try: unset;
```

### Values

This property is specified as one or both of the following values:

- [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md) *[optional]*
  - : A keyword specifying the priority order of the position-try fallback options. If omitted, defaults to `normal`.
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
  - : The keyword `none`, or a comma-separated list of `<position-area>` values, `<try-tactic>` options, and custom positions.

## Description

The `position-try` shorthand property can be used to specify the [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md) and [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) properties in a single declaration. It specifies the `position-try-order` and `position-try-fallbacks`, in that order. If the `position-try-order` component is omitted, it defaults to `normal`.

The `position-try-fallbacks` is a comma-separated list of one or more alternative position try fallback options for anchor-positioned elements to be placed relative to their associated anchor elements. When the element would otherwise overflow its inset-modified containing block, the browser will try placing the positioned element in these different fallback positions, in the order provided, until it finds a value that stops it from overflowing its container or the viewport.

The `position-try-order` prioritizes the `position-try-fallbacks` option applied to an anchor-positioned element when it first renders, based on which option creates the most space around the element in the given direction. If omitted, it is set to the property's initial value, which is `normal`, meaning the position-try fallback options are tried in the order they appear in the property.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try)

## Examples

### Basic `position-try` usage

This demo shows the effect of `position-try`.

#### HTML

The HTML includes two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that will become an anchor and an anchor-positioned element.

```html
<div class="anchor">⚓︎</div>

<div class="infobox">
  <p>This is an information box.</p>
</div>
```

#### CSS

In the CSS, the anchor is given an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) and has a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value of `absolute` set on it. We position it in the top-half of the viewport using [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) and [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) values:

```css hidden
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
  position: absolute;
  top: 100px;
  left: 45%;
}
```

```css hidden
.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
  text-align: center;
}

form {
  position: fixed;
  bottom: 2px;
  right: 2px;
}
```

We then include a custom position option — `--custom-bottom` — which positions the element below the anchor and gives it an appropriate margin:

```css
@position-try --custom-bottom {
  top: anchor(bottom);
  bottom: unset;
  margin-top: 10px;
}
```

We initially position the element above its anchor, and then set a `position-try` value on it that gives it a `position-try-order` of `most-height`, and a `position-try-fallbacks` list that just includes our custom fallback option:

```css
.infobox {
  position: fixed;
  position-anchor: --my-anchor;

  bottom: anchor(top);
  margin-bottom: 10px;
  justify-self: anchor-center;

  position-try: most-height --custom-bottom;
}
```

#### Result

The element appears below its anchor, even though it is initially positioned above it. This occurs because there is more vertical space below the anchor than there is above it. The `most-height` try order causes the `--custom-bottom` try fallback option to be applied, placing the positioned element in the position that gives its containing block the most height.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try)

## See also

- [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- [position-try-order](Web-CSS-Reference-Properties-position-try-order--e2800e30f2.md)
- The [@position-try](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) at-rule
- The [`<position-area>`](Web-CSS-Reference-Values-position-area_value--82c26edf35.md) value
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
- [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide
