---
title: MDN — `font-variant` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c84e53c5e803db0d38b22153495e59715e74d037b1951e00b299235eaf02ecd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 341
---

# MDN — `font-variant` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`font` CSS property](Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [`font-variant-alternates` CSS property](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) · [`font-variant-caps` CSS property](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md) · [`font-variant-east-asian` CSS property](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-variant/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-variant/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.font-variant`

## Reference text

The **`font-variant`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property allows you to set all the font variants for a font.

You can also set the `<font-variant-css2>` values of `font-variant` defined in CSS Level 2.1, (that is, `normal` or `small-caps`), by using the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand.

[MDN InteractiveExample — CSS Demo: font-variant](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

```css interactive-example-choice
font-variant: normal;
```

```css interactive-example-choice
font-variant: no-common-ligatures proportional-nums;
```

```css interactive-example-choice
font-variant: common-ligatures tabular-nums;
```

```css interactive-example-choice
font-variant: small-caps slashed-zero;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">
    <p>Difficult waffles</p>
    <table>
      <tbody>
        <tr>
          <td><span class="tabular">0O</span></td>
        </tr>
        <tr>
          <td><span class="tabular">3.14</span></td>
        </tr>
        <tr>
          <td><span class="tabular">2.71</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>
```

```css interactive-example
@font-face {
  font-family: "Fira Sans";
  src:
    local("FiraSans-Regular"),
    url("/shared-assets/fonts/FiraSans-Regular.woff2") format("woff2");
  font-weight: normal;
  font-style: normal;
}

section {
  font-family: "Fira Sans", sans-serif;
  margin-top: 10px;
  font-size: 1.5em;
}

#example-element table {
  margin-left: auto;
  margin-right: auto;
}

.tabular {
  border: 1px solid;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)
- [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md)
- [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)
- [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md)
- [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)

## Syntax

```css
font-variant: small-caps;
font-variant: common-ligatures small-caps;

/* Global values */
font-variant: inherit;
font-variant: initial;
font-variant: revert;
font-variant: revert-layer;
font-variant: unset;
```

### Values

This property is specified as a space-separated list of the following values:

- `normal`
  - : Specifies a normal font face. Each longhand property has an initial value of `normal`.

- `none`
  - : Sets the value of the [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md) as `none` and the values of the other longhand properties as `normal`, their initial value.

- `<common-lig-values>`, `<discretionary-lig-values>`, `<historical-lig-values>`, `<contextual-alt-values>`
  - : Specifies the keywords related to the [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md) longhand property. The possible values are `common-ligatures`, `no-common-ligatures`, `discretionary-ligatures`, `no-discretionary-ligatures`, `historical-ligatures`, `no-historical-ligatures`, `contextual`, and `no-contextual`.

- `stylistic()`, `historical-forms`, `styleset()`, `character-variant()`, `swash()`, `ornaments()`, `annotation()`
  - : Specifies the keywords and functions related to the [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md) longhand property.

- `small-caps`, `all-small-caps`, `petite-caps`, `all-petite-caps`, `unicase`, `titling-caps`
  - : Specifies the keywords and functions related to the [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md) longhand property. The `small-caps` value is the only non-`normal` font variant valid within the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand property.

- `<numeric-figure-values>`, `<numeric-spacing-values>`, `<numeric-fraction-values>`, `ordinal`, `slashed-zero`
  - : Specifies the keywords related to the [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md) longhand property. The possible values are `lining-nums`, `oldstyle-nums`, `proportional-nums`, `tabular-nums`, `diagonal-fractions`, `stacked-fractions`, `ordinal`, and `slashed-zero`.

- `<east-asian-variant-values>`, `<east-asian-width-values>`, `ruby`
  - : Specifies the keywords related to the [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md) longhand property. The possible values are `jis78`, `jis83`, `jis90`, `jis04`, `simplified`, `traditional`, `full-width`, `proportional-width`, and `ruby`.

- `sub`, `super`
  - : Specifies the keywords and functions related to the [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md) longhand property.

- `text`, `emoji`, `unicode`
  - : Specifies the keywords and functions related to the [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md) longhand property.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

## Examples

### Setting the small-caps font variant

#### HTML

```html
<p class="normal">Firefox rocks!</p>
<p class="small">Firefox rocks!</p>
```

#### CSS

```css
p.normal {
  font-variant: normal;
}
p.small {
  font-variant: small-caps;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant)

## See also

- [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md)
- [text-combine-upright](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md)
- [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
- SVG [font-variant](../web-svg/Web-SVG-Reference-Attribute-font-variant--24fa6a9849.md) attribute
