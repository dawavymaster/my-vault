---
title: MDN — `::first-letter` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eaaa5580226af9f9bf745ccf7c09b006392b4b955e87a8f65609fa034d379222
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — `::first-letter` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_first-letter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_first-letter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.first-letter`

## Reference text

The **`::first-letter`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) applies styles to the first letter of the first line of a [block container](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md), but only when not preceded by other content (such as images or inline tables).

[MDN InteractiveExample — CSS Demo: ::first-letter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

```css interactive-example
p::first-letter {
  font-size: 1.5rem;
  font-weight: bold;
  color: brown;
}
```

```html interactive-example
<p>
  Scientists exploring the depths of Monterey Bay unexpectedly encountered a
  rare and unique species of dragonfish. This species is the rarest of its
  species.
</p>

<p>
  When Robison and a team of researchers discovered this fish, they were aboard
  a week-long expedition.
</p>
```

The first letter of an element is not always trivial to identify:

- Punctuation that precedes or immediately follows the first letter is included in the match. Punctuation includes any Unicode character defined in the _open_ (Ps), _close_ (Pe), _initial quote_ (Pi), _final quote_ (Pf), and _other punctuation_ (Po) classes.
- Some languages have digraphs that are always capitalized together, like the `IJ` in Dutch. In these cases, both letters of the digraph should be matched by the `::first-letter` pseudo-element.
- A combination of the [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element and the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property may inject some text at the beginning of the element. In that case, `::first-letter` will match the first letter of this generated content.

> [!NOTE]
> CSS introduced the `::first-letter` notation (with two colons) to distinguish [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) from [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md). For backward compatibility, browsers also accept `:first-letter`, introduced earlier.
>
> Browser support for digraphs such as `IJ` in Dutch is poor. Check the compatibility table below to see the current state of support.

## Allowable properties

Only a small subset of CSS properties can be used with the `::first-letter` pseudo-element:

- All font properties: [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md), [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings), [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md), [font-language-override](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md), [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch), [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md), [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight), [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), [font-size-adjust](Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md), [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) and [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)
- All background properties: [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md), [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin), [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md), [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md), [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md), [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md), and [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode)
- All margin properties: [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md), [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md), [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md), [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md), [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
- All padding properties: [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- All border properties: the shorthands [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md), [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md), and the longhands properties
- The [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property
- The [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md), [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md), [word-spacing](Web-CSS-Reference-Properties-word-spacing--59776ec869.md) (when appropriate), [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), [float](Web-CSS-Reference-Properties-float--aff2662e61.md), [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) (only if `float` is `none`) CSS properties

## Syntax

```css
::first-letter {
  /* ... */
}
```

## Examples

### Basic drop cap

In this example we will use the `::first-letter` pseudo-element to create a drop cap effect on the first letter of the paragraph coming right after the `<h2>`.

#### HTML

```html
<h2>My heading</h2>
<p>
  Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy
  eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam
  voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet clita
  kasd gubergren, no sea takimata sanctus est.
</p>
<p>
  Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie
  consequat.
</p>
```

#### CSS

```css
p {
  width: 500px;
  line-height: 1.5;
}

h2 + p::first-letter {
  color: white;
  background-color: black;
  border-radius: 2px;
  box-shadow: 3px 3px 0 red;
  font-size: 250%;
  padding: 6px 3px;
  margin-right: 6px;
  float: left;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

### Effect on special punctuation and non-Latin characters

This example illustrates the effect of `::first-letter` on special punctuation and non-Latin characters.

#### HTML

```html
<p>
  Duis autem vel eum iriure dolor in hendrerit in vulputate velit esse molestie
  consequat.
</p>
<p>-The beginning of a special punctuation mark.</p>
<p>_The beginning of a special punctuation mark.</p>
<p>"The beginning of a special punctuation mark.</p>
<p>'The beginning of a special punctuation mark.</p>
<p>*The beginning of a special punctuation mark.</p>
<p>#The beginning of a special punctuation mark.</p>
<p>「特殊的汉字标点符号开头。</p>
<p>《特殊的汉字标点符号开头。</p>
<p>"特殊的汉字标点符号开头。</p>
```

#### CSS

```css
p::first-letter {
  color: red;
  font-size: 150%;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

### Styling first letter in SVG text element

In this example, we use the `::first-letter` pseudo-element to style the first letter of an SVG [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element.

> [!NOTE]
> At time of writing this feature has [limited support](#browser_compatibility).

#### HTML

```html
<svg viewBox="0 0 300 40">
  <text y="30">First letter in &lt;text&gt; SVG</text>
</svg>
```

#### CSS

```css
text {
  font-family: sans-serif;
}

text::first-letter {
  font-family: serif;
  font-size: 2rem;
  font-weight: 600;
  fill: tomato;
  stroke: indigo;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::first-letter)

## See also

- [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)
