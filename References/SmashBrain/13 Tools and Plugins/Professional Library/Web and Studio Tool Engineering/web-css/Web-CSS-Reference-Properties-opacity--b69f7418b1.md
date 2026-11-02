---
title: MDN — `opacity` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6d45fc05e4f2732da22e1b650fb10f52de0bf5bb69baff3987acb180ec40aeb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 896
---

# MDN — `opacity` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pointer events](../web-api/Web-API-Pointer_events--0fa76f2be1.md) · [ARIA: aria-hidden attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.opacity`

## Reference text

The **`opacity`** [CSS](Web-CSS--2f6ea8623d.md) property sets the opacity of an element. Opacity is the degree to which content behind an element is hidden, and is the opposite of transparency.

[MDN InteractiveExample — CSS Demo: opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

```css interactive-example-choice
opacity: 0;
```

```css interactive-example-choice
opacity: 0.33;
```

```css interactive-example-choice
opacity: 1;
```

```html interactive-example
<section class="default-example" id="default-example">
  <p id="example-element">
    London. Michaelmas term lately over, and the Lord Chancellor sitting in
    Lincoln's Inn Hall. Implacable November weather. As much mud in the streets
    as if the waters had but newly retired from the face of the earth, and it
    would not be wonderful to meet a Megalosaurus, forty feet long or so,
    waddling like an elephantine lizard up Holborn Hill.
  </p>
</section>
```

```css interactive-example
#example-element {
  background-color: #963770;
  color: white;
  padding: 1em;
}
```

## Syntax

```css
opacity: 0.9;
opacity: 90%;

/* Global values */
opacity: inherit;
opacity: initial;
opacity: revert;
opacity: revert-layer;
opacity: unset;
```

### Values

- `<alpha-value>`
  - : A [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) in the range `0.0` to `1.0`, inclusive, or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) in the range `0%` to `100%`, inclusive, representing the opacity of the channel (that is, the value of its alpha channel). Any value outside the interval, though valid, is clamped to the nearest limit in the range.

    | Value                                                  | Meaning                                                                       |
    | ------------------------------------------------------ | ----------------------------------------------------------------------------- |
    | `0`                                                    | The element is fully transparent (that is, invisible).                        |
    | Any [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) strictly between `0` and `1` | The element is translucent (that is, content behind the element can be seen). |
    | `1` (default value)                                    | The element is fully opaque (visually solid).                                 |

## Description

`opacity` applies to the element as a whole, including its contents, even though the value is not inherited by child elements. Thus, the element and its children all have the same opacity relative to the element's background, even if they have different opacities relative to one another.

To change the opacity of a background only, use the [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) property with a [color value](Web-CSS-Reference-Values-color_value--d48afe8bad.md) that allows for an alpha channel. For example:

```css
background: rgb(0 0 0 / 40%);
```

When `opacity` value is set to `0`, the element and all of its children appear invisible, but they are still part of the DOM. That means they still register [pointer events](../web-api/Web-API-Pointer_events--0fa76f2be1.md) and, if the elements are in a tabbing order, they do get focus. For good usability, make sure to make such elements visible when they receive user interactions or use the CSS [pointer-events](Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) property to disable pointer events and take the element out of the tab order by disabling with the `disabled` attribute or setting [`tab-index="-1"`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) for non-form-related interactive elements.

Using `opacity` with a value other than `1` places the element in a new [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md).

Opacity alone should not be used to provide information to screen readers. Use the HTML [`hidden`](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute, CSS [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md), or CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) style properties. It's best to avoid using [`aria-hidden`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) attribute, but if the element is hidden with opacity, then hide it from screen readers as well.

### Transitioning opacity

When [transitioning](Web-CSS-Guides-Transitions--20447be368.md) the opacity of elements as you add them to the page when content was formerly hidden with [`visibility: hidden`](Web-CSS-Reference-Properties-visibility--1a31c14c53.md), [`display: none`](Web-CSS-Reference-Properties-display--50b77cc262.md), or [`content-visibility: hidden`](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md), you need to include both a [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) and [`transition-behavior: allow-discrete`](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md):

```css
.card {
  transition:
    opacity 5s,
    display 5s;
  background-color: orange;

  transition-behavior: allow-discrete;
  @starting-style {
    opacity: 0;
  }
}

.card.hidden {
  display: none;
  opacity: 0;
}
```

To enable first-style transitions, `@starting-style` rules are needed. In the above code, setting `opacity: 0` in `@starting-style` provides a starting point for the transition when the element receives its initial style update. For more details, see [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md).

Setting `transition-behavior: allow-discrete` is required to transition to `display: none`. See the [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) property for more details.

## Accessibility

If text opacity is adjusted, it is important to ensure that the contrast ratio between the color of the text and the background the text is placed over is high enough that people experiencing low vision conditions will be able to read the content of the page.

Color contrast ratio is determined by comparing the luminosity of the opacity-adjusted text and background color values. In order to meet current [Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/), a ratio of 4.5:1 is required for text content and 3:1 for larger text such as headings. Large text is defined as 18.66px and [bold](Web-CSS-Reference-Properties-font-weight--d4108eda1d.md) or larger, or 24px or larger.

- [WebAIM: Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.3 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html)

Various operating systems provide a preference for reducing transparency. To set the `opacity` based on the user's operating systems transparency preferences, use the [`prefers-reduced-transparency`](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md) media query.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

## Examples

### Setting opacity

The following example demonstrates how the `opacity` property changes the opacity of the entire element and content, thus making the text very hard to read.

#### HTML

```html
<div class="light">You can barely see this.</div>
<div class="medium">This is easier to see.</div>
<div class="heavy">This is very easy to see.</div>
```

#### CSS

```css
div {
  background-color: yellow;
  font-weight: bold;
  font-size: 130%;
}
.light {
  opacity: 0.2; /* Barely see the text over the background */
}
.medium {
  opacity: 0.5; /* See the text more clearly over the background */
}
.heavy {
  opacity: 0.9; /* See the text very clearly over the background */
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

### Setting opacity on hover

In the following example opacity is changed on hover, so the striped background image on the parent element shows through the image.

#### HTML

```html
<div class="wrapper">
  <img
    src="/shared-assets/images/examples/dino.svg"
    alt="MDN Dino"
    width="128"
    height="146"
    class="opacity" />
</div>
```

#### CSS

```css
img.opacity {
  opacity: 1;
}

img.opacity:hover {
  opacity: 0.5;
}

.wrapper {
  width: 200px;
  height: 160px;
  background-color: #f03cc3;
  background-image: linear-gradient(
    90deg,
    transparent 50%,
    rgb(255 255 255 / 50%) 50%
  );
  background-size: 20px 20px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

### Styling based on user preferences

To style elements based on user's operating systems transparency preferences, use the [`prefers-reduced-transparency`](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md) media query. The following example demonstrates how to use the `prefers-color-scheme` media query to specify the desired `opacity` based on the user's preferences.

```css
.element {
  opacity: 0.5;
}

@media (prefers-reduced-transparency) {
  .element {
    opacity: 1;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity)

## See also

- [`prefers-reduced-transparency`](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md) media query
- [CSS color](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- SVG [opacity](../web-svg/Web-SVG-Reference-Attribute-opacity--822809cfc7.md) attribute
