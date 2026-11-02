---
title: MDN — `@font-feature-values` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-feature-values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 981ec1f32c218832d3a3597f2c45ef8d6ff5ece91471c590b08543476e8f8e8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 354
---

# MDN — `@font-feature-values` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`font-display` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-feature-values-font-display--42df9e5522.md) · [`font-variant-alternates` CSS property](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-feature-values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-feature-values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-feature-values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.font-feature-values`

## Reference text

The **`@font-feature-values`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) lets you use a common name in the [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) property for features activated differently in OpenType. This can help simplify your CSS when using multiple fonts.

The `@font-feature-values` at-rule may be used either at the top level of your CSS or inside any CSS conditional-group at-rule.

## Syntax

```css
@font-feature-values Font Name {
  font-display: swap;
  @styleset {
    nice-style: 12;
  }
  @swash {
    fancy: 2;
  }
}
```

Each `@font-feature-values` block can contain a list of feature value blocks (listed below), as well as the [font-display](Web-CSS-Reference-At-rules--font-feature-values-font-display--42df9e5522.md) descriptor.

### Feature value blocks

- `@swash`
  - : Specifies a feature name that will work with the [swash()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). A swash feature value definition allows only one value: `ident1: 2` is valid, but `ident2: 2 4` isn't.
- `@annotation`
  - : Specifies a feature name that will work with the [annotation()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). An annotation feature value definition allows only one value: `ident1: 2` is valid, but `ident2: 2 4` isn't.
- `@ornaments`
  - : Specifies a feature name that will work with the [ornaments()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). An ornaments feature value definition allows only one value: `ident1: 2` is valid, but `ident2: 2 4` isn't.
- `@stylistic`
  - : Specifies a feature name that will work with the [stylistic()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). A stylistic feature value definition allows only one value: `ident1: 2` is valid, but `ident2: 2 4` isn't.
- `@styleset`
  - : Specifies a feature name that will work with the [styleset()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). A styleset feature value definition allows an unlimited number of values: `ident1: 2 4 12 1` maps to the OpenType values `ss02`, `ss04`, `ss12`, and `ss01`. Note that values higher than `99` are valid, but don't map to any OpenType values and are ignored.
- `@character-variant`
  - : Specifies a feature name that will work with the [character-variant()](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) functional notation of [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md). A character-variant feature value definition allows either one or two values: `ident1: 3` maps to `cv03=1`, and `ident2: 2 4` maps to `cv02=4`, but `ident2: 2 4 5` is invalid.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-feature-values)

## Examples

### Using @styleset in a @font-feature-values rule

```css
/* At-rule for "nice-style" in Font One */
@font-feature-values Font One {
  @styleset {
    nice-style: 12;
  }
}

/* At-rule for "nice-style" in Font Two */
@font-feature-values Font Two {
  @styleset {
    nice-style: 4;
  }
}

/* Apply the at-rules with a single declaration */
.nice-look {
  font-variant-alternates: styleset(nice-style);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-feature-values)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-feature-values)

## See also

- The [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) property that uses values that this at-rule defines.
