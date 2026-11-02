---
title: MDN — `font-kerning` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7880eacc541df15c0893eeaec0fd0d3d98304fca9e97b7ae784ee6b2e9d2c496
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — `font-kerning` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-synthesis` CSS property](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) · [`font-variant` CSS property](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) · [`font-variant-alternates` CSS property](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) · [`font-variant-caps` CSS property](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md) · [`font-variant-east-asian` CSS property](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-kerning/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-kerning/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-kerning`

## Reference text

The **`font-kerning`** [CSS](Web-CSS--2f6ea8623d.md) property sets the use of the kerning information stored in a font.

[MDN InteractiveExample — CSS Demo: font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

```css interactive-example-choice
font-kerning: auto;
```

```css interactive-example-choice
font-kerning: normal;
```

```css interactive-example-choice
font-kerning: none;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    "We took Tracy to see 'THE WATERFALL' in W. Virginia."
  </div>
</section>
```

```css interactive-example
section {
  font-family: serif;
}
```

_Kerning_ affects how letters are spaced. In _well-kerned_ fonts, this feature makes character spacing more uniform and pleasant to read by reducing white space between certain character combinations.

In the image below, for instance, the examples on the left do not use kerning, while the ones on the right do:

[Source image: Example of font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning/font-kerning.png)

## Syntax

```css
font-kerning: auto;
font-kerning: normal;
font-kerning: none;

/* Global values */
font-kerning: inherit;
font-kerning: initial;
font-kerning: revert;
font-kerning: revert-layer;
font-kerning: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The browser determines whether font kerning should be used or not. For example, some browsers will disable kerning on small fonts, since applying it could harm the readability of text.
- `normal`
  - : Font kerning information stored in the font must be applied.
- `none`
  - : Font kerning information stored in the font is disabled.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

## Examples

### Enabling and disabling kerning

#### HTML

```html
<div id="kern"></div>
<div id="no-kern"></div>
<textarea id="input">AV T. ij</textarea>
```

#### CSS

```css
div {
  font-size: 2rem;
  font-family: serif;
}

#no-kern {
  font-kerning: none;
}

#kern {
  font-kerning: normal;
}
```

#### JavaScript

```js
const input = document.getElementById("input");
const kern = document.getElementById("kern");
const noKern = document.getElementById("no-kern");

input.addEventListener("keyup", () => {
  kern.textContent = input.value; /* Update content */
  noKern.textContent = input.value;
});

kern.textContent = input.value; /* Initialize content */
noKern.textContent = input.value;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)

## See also

- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md), [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md), [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md), [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md)
