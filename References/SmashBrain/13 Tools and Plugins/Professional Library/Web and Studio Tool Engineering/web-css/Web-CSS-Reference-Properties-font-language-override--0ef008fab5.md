---
title: MDN — `font-language-override` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01e9ee69645d16967949e66348d929dd14e9abc94969402e082abc9cc6963fad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — `font-language-override` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-kerning` CSS property](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md) · [`font-synthesis` CSS property](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) · [`font-variant` CSS property](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) · [`font-variant-alternates` CSS property](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) · [`font-variant-caps` CSS property](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-language-override/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-language-override/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-language-override`

## Reference text

The **`font-language-override`** [CSS](Web-CSS--2f6ea8623d.md) property controls the use of language-specific glyphs in a typeface.

By default, HTML's `lang` attribute tells browsers to display glyphs designed specifically for that language. For example, a lot of fonts have a special character for the digraph `fi` that merge the dot on the "i" with the "f." However, if the language is set to Turkish the typeface will likely know not to use the merged glyph; Turkish has two versions of the "i," one with a dot (`i`) and one without (`ı`), and using the ligature would incorrectly transform a dotted "i" into a dotless "i."

The `font-language-override` property lets you override the typeface behavior for a specific language. This is useful, for example, when the typeface you're using lacks proper support for the language. For instance, if a typeface doesn't have proper rules for the Azeri language, you can force the font to use Turkish glyphs, which follow similar rules.

## Syntax

```css
/* Keyword value */
font-language-override: normal;

/* <string> values */
font-language-override: "ENG"; /* Use English glyphs */
font-language-override: "TRK"; /* Use Turkish glyphs */

/* Global values */
font-language-override: inherit;
font-language-override: initial;
font-language-override: revert;
font-language-override: revert-layer;
font-language-override: unset;
```

### Values

This property is specified as a single value from the following list:

- `normal`
  - : Tells the browser to use font glyphs that are appropriate for the language specified by the `lang` attribute. This is the default value.
- [string](Web-CSS-Reference-Values-string--e0166458c2.md)
  - : Tells the browser to use font glyphs that are appropriate for the language specified by the string. The string must match a language tag found in the [OpenType language system](https://learn.microsoft.com/en-us/typography/opentype/spec/languagetags). For example, "ENG" is English, and "KOR" is Korean.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override)

## Examples

### Using Danish glyphs

#### HTML

```html
<p class="para1">Default language setting.</p>
<p class="para2">
  This is a string with the <code>font-language-override</code> set to Danish.
</p>
```

#### CSS

```css
p.para1 {
  font-language-override: normal;
}

p.para2 {
  font-language-override: "DAN";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-language-override)

## See also

- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md), [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md), [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md), [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md).
