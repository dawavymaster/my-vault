---
title: MDN — `position-try-order` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98fb93034d7696ca8838dcbe948222672581c89d0da90f237baaece57c179154
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 648
---

# MDN — `position-try-order` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [`@position-try` CSS at-rule](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) · [`anchor-name` CSS property](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-try-order/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-try-order/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.position-try-order`

## Reference text

The **`position-try-order`** [CSS](Web-CSS--2f6ea8623d.md) property allows you to prioritize the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) option applied to an anchor-positioned element when it first renders, based on which option creates the most space around the element in the given direction.

## Syntax

```css
/* Keyword values */
position-try-order: normal;
position-try-order: most-height;
position-try-order: most-width;
position-try-order: most-block-size;
position-try-order: most-inline-size;

/* Global values */
position-try-order: inherit;
position-try-order: initial;
position-try-order: revert;
position-try-order: revert-layer;
position-try-order: unset;
```

### Values

The `position-try-order` property may be specified as either the keyword value `normal` or a `<try-size>`.

- `normal`
  - : The default. No position-try fallback options will be tried when the element is first rendered.
- `<try-size>`
  - : Defines which criteria will be used to determine what try fallback should be applied to the anchor-positioned element when it initially renders. Available values are:
    - `most-height`
      - : Applies the position try fallback option that gives the element the most vertical space.
    - `most-width`
      - : Applies the position try fallback option that gives the element the most horizontal space.
    - `most-block-size`
      - : Applies the position try fallback option that gives the element the most space in the block direction.
    - `most-inline-size`
      - : Applies the position try fallback option that gives the element the most space in the inline direction.

## Description

The `position-try-order` property has a slightly different focus from the rest of the position-try features, in that it influences which position-try fallback option is applied when the positioned element is first displayed, rather than when it is being scrolled. For example, you might want to initially display the element in a space that has more available height or width than the default initial position.

The browser tests the available `position-try-fallbacks` to find which one gives the anchor-positioned element the most space in the specified direction. It will then apply that option, overriding the element's initial styling when the page first renders.

If no position try fallback option is available that provides more width/height than the initial positioning assigned to the element, no position try option will be applied, the same as if `position-try-order` were set to `normal`.

For detailed information on anchor features and position try option usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide.

The `position-try-order` property, along with the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property, can also be set by using the [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order)

## Examples

### Basic usage

This example shows the effect of `position-try-order`.

#### HTML

The HTML includes two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that will become an anchor and an anchor-positioned element.

```html
<div class="anchor">⚓︎</div>

<div class="infobox">
  <p>This is an information box.</p>
</div>
```

#### CSS

In the CSS, we start by setting a `position-try-order` value of `normal` on the anchor-positioned element, so it is easier to find when we ask you to edit it later on:

```css
.infobox {
  position-try-order: normal;
}
```

The anchor is given an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) and a large [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) to position it near center of the viewport:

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
  margin: 90px auto;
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
```

We include a custom position option named `--custom-bottom`, which will positions the anchor-positioned element below the anchor and give it an appropriate margin:

```css
@position-try --custom-bottom {
  top: anchor(bottom);
  bottom: unset;
  margin-top: 10px;
}
```

We initially position the anchor-positioned element above its anchor, and then give it our custom position option using the `position-try-fallbacks` property.

```css
.infobox {
  position: fixed;
  position-anchor: --my-anchor;

  bottom: anchor(top);
  margin-bottom: 10px;
  justify-self: anchor-center;

  position-try-fallbacks: --custom-bottom;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order)

Initially, the anchor-positioned element is positioned above its anchor, which is the default position we've given it.

Now open the example in the MDN Playground by pressing the **Play** button, run the example, then change the `position-try-order` to `most-height` or `most-block-size`. When the example re-renders, the anchor-positioned element is positioned below its anchor: `--custom-bottom` fallback is applied because it gives the positioned element more surrounding height than the default position.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-order)

## See also

- [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- The [@position-try](Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) at-rule
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
- [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide
