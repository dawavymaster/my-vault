---
title: MDN — `interpolate-size` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46d74efd75a68b08cb78fe51b8cace4212460028e7c36770e6b52f9f9288149a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
upstream_status:
- experimental
---

# MDN — `interpolate-size` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`flex-basis` CSS property](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interpolate-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interpolate-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.interpolate-size`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

The **`interpolate-size`** [CSS](Web-CSS--2f6ea8623d.md) property allows you to enable [animations](Web-CSS-Guides-Animations--e40e6db0ad.md) and [transitions](Web-CSS-Guides-Transitions--20447be368.md) between a [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value and an [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size), [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md), or [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content).

This property is typically used to animate the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and/or [height](Web-CSS-Reference-Properties-height--40f535d07f.md) of a container between a `<length-percentage>` and the full size of its content (i.e., between "closed" and "open" or "hide" and "reveal" states) when animating a non-box-model CSS property, such as [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md), is not a viable solution.

> [!NOTE]
> The behavior opted-into by `interpolate-size` cannot be enabled by default across the web because many sites in the wild use stylesheets that assume intrinsic size values cannot be animated. Enabling it by default would cause several backwards-compatibility issues (see relevant [CSS WG discussion](https://github.com/w3c/csswg-drafts/issues/626#issuecomment-2071016522)).

## Syntax

```css
/* Keyword values */
interpolate-size: allow-keywords;
interpolate-size: numeric-only;

/* Global values */
interpolate-size: inherit;
interpolate-size: initial;
interpolate-size: revert;
interpolate-size: revert-layer;
interpolate-size: unset;
```

### Values

This property is specified as one of the following keyword values:

- `allow-keywords`
  - : Enables [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) between a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value and an intrinsic size value, to allow animation between the two.
- `numeric-only`
  - : The default behavior — intrinsic size values cannot be interpolated.

## Description

Setting `interpolate-size: allow-keywords` enables interpolation between a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value and an intrinsic size value. Note that it does not enable animating between two intrinsic size values. One end of the animation must be a `<length-percentage>`.

The `interpolate-size` value is inherited, so animating to (or from) an intrinsic size value can be enabled for an entire document by setting it on the document root:

```css
:root {
  interpolate-size: allow-keywords;
}
```

If you want to limit the scope, you can set it on the relevant container element. The following enables interpolating intrinsic sizes only for [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md) and its descendants:

```css
main {
  interpolate-size: allow-keywords;
}
```

> [!NOTE]
> The [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) function's return values can also be interpolated. In effect, including `calc-size()` in a property value automatically applies `interpolate-size: allow-keywords` to the selection. However, because `interpolate-size` is inherited as explained above, it is the preferred solution for enabling intrinsic size animations in most cases. You should only use `calc-size()` to enable intrinsic size animations if they also require calculations.

### Values that can be interpolated

The following intrinsic values can currently be opted-in to animations:

- `auto`
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
- `content` (for containers sized using [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

## Examples

### Basic `interpolate-size` usage

This example demonstrates how to set `interpolate-size: allow-keywords` on a document to enable animations involving an intrinsic size. The demo features a character badge/"name tag", which can be hovered or focused to reveal information about the character. The reveal is handled by a [height](Web-CSS-Reference-Properties-height--40f535d07f.md) transition between a set length and `max-content`.

#### HTML

The HTML contains a single [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element with [`tabindex="0"`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) set on it so it can receive keyboard focus. The `<section>` contains [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) and [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md) elements, each with their own child content.

```html
<section tabindex="0">
  <header>
    <h2>Tanuki</h2>
  </header>
  <main>
    <p>Tanuki is the silent phantom of MDN.</p>
    <ul>
      <li><strong>Height</strong>: 3.03m</li>
      <li><strong>Weight</strong>: 160kg</li>
      <li><strong>Tech Fu</strong>: 7</li>
      <li><strong>Bad Jokes</strong>: 9</li>
    </ul>
  </main>
</section>
```

#### CSS

```css hidden
* {
  box-sizing: border-box;
}

section {
  font-family: "Helvetica", "Arial", sans-serif;
  width: 175px;
  border-radius: 5px;
  background: #eeeeee;
  box-shadow:
    inset 1px 1px 4px rgb(255 255 255 / 0.5),
    inset -1px -1px 4px rgb(0 0 0 / 0.5);
}

header {
  padding: 0.7rem;
  border-bottom: 2px solid #cccccc;
}

main {
  padding: 10px;
}

h2 {
  margin: 0;
  font-weight: normal;
  font-size: 1.1rem;
  text-align: center;
  letter-spacing: 1px;
}

p,
li {
  font-size: 0.8rem;
  line-height: 1.5;
}

p {
  margin-top: 0;
}
```

In the CSS, we first set `interpolate-size: allow-keywords` on the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root), to enable it for the whole document.

```css
:root {
  interpolate-size: allow-keywords;
}
```

We then set the `<section>`'s [height](Web-CSS-Reference-Properties-height--40f535d07f.md) to `2.5rem` and [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) to `hidden` so only the `<header>` is shown by default, then specify a `transition` that animates the `<section>` `height` over 1 second during state change. Finally, we set the `<section>` `height` on [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md) to `max-content`.

```css
section {
  height: 2.5rem;
  overflow: hidden;
  transition: height ease 1s;
}

section:hover,
section:focus {
  height: max-content;
}
```

The rest of the CSS has been hidden for brevity.

#### Result

Try hovering over the `<section>` or focusing it via the keyboard — it will animate to its full height, revealing all the content.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)

## See also

- [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
- [Animate to height: auto; (and other intrinsic sizing keywords) in CSS](https://developer.chrome.com/docs/css-ui/animate-to-height-auto) on developer.chrome.com (2024)
