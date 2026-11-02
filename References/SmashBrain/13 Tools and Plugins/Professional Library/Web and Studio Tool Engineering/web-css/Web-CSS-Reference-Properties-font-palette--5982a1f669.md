---
title: MDN — `font-palette` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a1158ad923ed440716fc10a7e3017d484776b8567794700ae92cfa41f38c5aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — `font-palette` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`base-palette` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) · [`font-family` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) · [`override-colors` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-palette/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-palette/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-palette`

## Reference text

The **`font-palette`** [CSS](Web-CSS--2f6ea8623d.md) property allows specifying one of the many palettes contained in a [color font](https://www.colorfonts.wtf/) that a user agent may use for the font. Users can also override the values in a palette or create a new palette by using the [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule.

> [!NOTE]
> A `font-palette` palette takes precedence when coloring a font. The [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property will not override a font palette, even if specified with [!important](Web-CSS-Reference-Values-important--6b6df3ee0b.md).

## Syntax

```css
/* Using a font-defined palette */
font-palette: normal;

/* Using a user-defined palette */
font-palette: --one;

/* Creating a new palette by blending two others */
font-palette: palette-mix(in lch, --blue, --yellow);
```

### Values

This property is specified as a single value from the following list:

- `normal`
  - : Specifies the default color palette or the default glyph colorization (set by the font maker) to be used for the font. With this setting, the palette in the font at index 0 is rendered.
- `light`
  - : Specifies the first palette in the font that matches 'light' to be used for the font. Some fonts contain metadata that identify a palette as applicable for a light (close to white) background. If a font does not have this metadata, the `light` value behaves as `normal`.
- `dark`
  - : Specifies the first palette in the font that matches 'dark' to be used for the font. Some fonts contain metadata that identify a palette as applicable for a dark (close to black) background. If a font does not have this metadata, the value behaves as `normal`.
- [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
  - : Allows you to specify your own values for the font palette by using the `<palette-identifier>` of a [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule.
- [palette-mix()](Web-CSS-Reference-Properties-font-palette-palette-mix--fd5c4d8774.md)
  - : Creates a new `font-palette` value by blending together two `font-palette` values by specified percentages and color interpolation methods.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette)

## Examples

### Specifying a dark palette

This example allows you to use the first palette marked as _dark_ (works best on a near black background) by the font-maker.

```css
@media (prefers-color-scheme: dark) {
  .banner {
    font-palette: dark;
  }
}
```

### Animating between two palettes

This example illustrates how to animate `font-palette` value changes to create a smooth font animation.

#### HTML

The HTML contains a single paragraph of text to animate:

```html
<p>color-palette<br />animation</p>
```

#### CSS

In the CSS, we import a [color font](https://www.colorfonts.wtf/) called [Nabla](https://nabla.typearture.com/) from [Google Fonts](https://fonts.google.com/?coloronly=true), and define two custom `font-palette` values using the [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule. We then create [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) that animate between these two palettes, and apply this animation to our paragraph.

```css
@import "https://fonts.googleapis.com/css2?family=Nabla&display=swap";

@font-palette-values --blue-nabla {
  font-family: "Nabla";
  base-palette: 2; /* this is Nabla's blue palette */
}

@font-palette-values --grey-nabla {
  font-family: "Nabla";
  base-palette: 3; /* this is Nabla's grey palette */
}

@keyframes animate-palette {
  from {
    font-palette: --grey-nabla;
  }

  to {
    font-palette: --blue-nabla;
  }
}

p {
  font-family: "Nabla", fantasy;
  font-size: 5rem;
  margin: 0;
  text-align: center;
  animation: animate-palette 4s infinite alternate linear;
}
```

#### Result

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette)

> [!NOTE]
> Browsers that still implement `discrete` `font-palette` animation will flip between the two palettes rather than smoothly animating.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette)

## See also

- [palette-mix()](Web-CSS-Reference-Properties-font-palette-palette-mix--fd5c4d8774.md)
- [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
- [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) descriptor
- [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) descriptor
- [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) descriptor
