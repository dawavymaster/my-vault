---
title: MDN — `font-feature-settings` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0a9031ceacd133d0706de4599c248c5a0c005a48d6a3f60f8377f00d1f7bb94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 292
---

# MDN — `font-feature-settings` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-stretch` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) · [`font-style` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md) · [`font-variation-settings` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md) · [`font-weight` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-feature-settings/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-feature-settings/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-feature-settings`

## Reference text

The **`font-feature-settings`** [CSS](Web-CSS--2f6ea8623d.md) property controls advanced typographic features in OpenType fonts.

[MDN InteractiveExample — CSS Demo: font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings)

```css interactive-example-choice
font-feature-settings: normal;
```

```css interactive-example-choice
font-feature-settings: "liga" 0;
```

```css interactive-example-choice
font-feature-settings: "tnum";
```

```css interactive-example-choice
font-feature-settings: "smcp", "zero";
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

## Syntax

```css
/* Use the default settings */
font-feature-settings: normal;

/* Set values for OpenType feature tags */
font-feature-settings: "smcp";
font-feature-settings: "smcp" on;
font-feature-settings: "swsh" 2;
font-feature-settings:
  "smcp",
  "swsh" 2;

/* Global values */
font-feature-settings: inherit;
font-feature-settings: initial;
font-feature-settings: revert;
font-feature-settings: revert-layer;
font-feature-settings: unset;
```

Whenever possible, Web authors should instead use the [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) shorthand property or an associated longhand property such as [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md) or [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md).

These lead to more effective, predictable, understandable results than `font-feature-settings`, which is a low-level feature designed to handle special cases where no other way exists to enable or access an OpenType font feature. In particular, `font-feature-settings` shouldn't be used to enable small caps.

### Values

This property is specified as either the keyword `normal` or as a comma-separated list of `<feature-tag-value>` values. When rendering text, the list of OpenType `<feature-tag-value>` values are passed to the text layout engine to enable or disable font features.

- `normal`
  - : Indicates that text is laid out using default font settings. This is the default value.
- `<feature-tag-value>`
  - : Represents a space-separated tuple consisting of a tag name and an optional value.
    - Tag name
      - : The tag name is always a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) of four [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters. If the tag name has more or fewer characters or if it contains characters outside the `U+20` – `U+7E` code point range, the descriptor is invalid.
    - Optional value
      - : The optional value can be a positive integer or the keyword `on` or `off`. The keywords `on` and `off` are synonyms for the values `1` and `0`, respectively. If no value is set, the default is `1`. For non-boolean OpenType features (e.g., [stylistic alternates](https://learn.microsoft.com/en-ca/typography/opentype/spec/features_pt#tag-salt)), the value implies a particular glyph to be selected; for boolean features, the value turns the feature on or off.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings)

## Examples

### Enabling various font features

```css
/* use small-cap alternate glyphs */
.small-caps {
  font-feature-settings: "smcp" on;
}

/* convert both upper and lowercase to small caps (affects punctuation also) */
.all-small-caps {
  font-feature-settings: "c2sc", "smcp";
}

/* use zeros with a slash through them to differentiate from "O" */
.nice-zero {
  font-feature-settings: "zero";
}

/* enable historical forms */
.historical {
  font-feature-settings: "hist";
}

/* disable common ligatures, usually on by default */
.no-ligatures {
  font-feature-settings: "liga" 0;
}

/* enable tabular (monospaced) figures */
td.tabular {
  font-feature-settings: "tnum";
}

/* enable automatic fractions */
.fractions {
  font-feature-settings: "frac";
}

/* use the second available swash character */
.swash {
  font-feature-settings: "swsh" 2;
}

/* enable stylistic set 7 */
.fancy-style {
  font-family: "Gabriola", cursive;
  font-feature-settings: "ss07";
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-feature-settings)

## See also

- [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
- [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md)
- [font-style](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md)
- [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)
- [font-variation-settings](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)
- [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md)
- [unicode-range](Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md)
- [OpenType feature tags](https://learn.microsoft.com/en-us/typography/opentype/spec/featurelist) list
- [OpenType features in CSS](https://sparanoid.com/lab/opentype-features/)
