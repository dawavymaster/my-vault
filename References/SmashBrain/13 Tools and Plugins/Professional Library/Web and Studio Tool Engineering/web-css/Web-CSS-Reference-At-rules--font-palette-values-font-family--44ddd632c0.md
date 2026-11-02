---
title: MDN — `font-family` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cdda843541300285b0f2abd2afe24fee2a23b074d0f23bf17402379589c148ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — `font-family` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`override-colors` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) · [`font-family` CSS property](Web-CSS-Reference-Properties-font-family--7918a8cf5e.md) · [`font-palette` CSS property](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) · [`<dashed-ident>` CSS type](Web-CSS-Reference-Values-dashed-ident--2392119925.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/font-family/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/font-family/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-palette-values.font-family`

## Reference text

The [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) [descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor) **`font-family`** is used to specify which font-family palette values are to be applied to. This need to match exactly the values used when setting the CSS [font-family](Web-CSS-Reference-Properties-font-family--7918a8cf5e.md).

## Syntax

```css
@font-palette-values --Dark-mode {
  font-family: "Bungee Spice";
  /* other palette settings follow */
}
```

Other palette values that follow apply only to the specified font family. You can create [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) for other font families by using the same [&lt;dashed-ident&gt;s](Web-CSS-Reference-Values-dashed-ident--2392119925.md). This means that if you have multiple Color Fonts and can use the same identifier for each.

### Values

- `<family-name>`
  - : Specifies the name of the [font-family](Web-CSS-Reference-Properties-font-family--7918a8cf5e.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family)

## Examples

### Using matching family names

In this example, when the `font-family` descriptor is used in the [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule, the same value is used for the `font-family`, as when it is declared.

#### HTML

```html
<h2>This is spicy</h2>
<h2 class="extra-spicy">This is extra hot & spicy</h2>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Bungee+Spice";
@font-palette-values --bungee-extra-spicy {
  font-family: "Bungee Spice";
  override-colors:
    0 darkred,
    1 red;
}

h2 {
  font-family: "Bungee Spice", fantasy;
}

h2.extra-spicy {
  font-palette: --bungee-extra-spicy;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family)

### Using the same palette identifier for multiple font-families

In this example, two [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rules are set for two font families, but both the at-rules use the same dashed-ident identifier, `--Dark-Mode`. This helps to set the [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) property for multiple elements, `h1` and `h2` in this case, at the same time. This can be useful when you want to update font colors to match your site's branding.

```css
@font-palette-values --Dark-Mode {
  font-family: "Bungee Spice";
  /* palette settings for Bungee Spice */
}

@font-palette-values --Dark-Mode {
  font-family: "Bixa";
  /* palette settings for Bixa */
}

h1,
h2 {
  font-palette: --Dark-Mode;
}

h1 {
  font-family: "Bungee Spice", fantasy;
}

h2 {
  font-family: "Bixa", fantasy;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/font-family)

## See also

- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
- [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
- [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) descriptor
- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) property
- [CSSFontPaletteValuesRule.fontFamily](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/fontFamily)
