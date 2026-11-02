---
title: MDN — `text-decoration` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 127cb2a5ce022351253b2e62033789cee549bb9bfc9a7ea05c64eae585efc128
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — `text-decoration` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`list-style` CSS property](Web-CSS-Reference-Properties-list-style--6a9651798c.md) · [`text-decoration-color` CSS property](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md) · [`text-decoration-line` CSS property](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) · [`text-decoration-skip-ink` CSS property](Web-CSS-Reference-Properties-text-decoration-skip-ink--118753128d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.text-decoration`

## Reference text

The **`text-decoration`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the appearance of decorative lines on text. It is a shorthand for [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), and the newer [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md) property.

Text decorations are drawn across descendant text elements. This means that if an element specifies a text decoration, then a child element can't remove the decoration. For example, in the markup `<p>This text has <em>some emphasized words</em> in it.</p>`, the style rule `p { text-decoration: underline; }` would cause the entire paragraph to be underlined. The style rule `em { text-decoration: none; }` would not cause any change; the entire paragraph would still be underlined. However, the rule `em { text-decoration: overline; }` would cause a second decoration to appear on "some emphasized words".

[MDN InteractiveExample — CSS Demo: text-decoration](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

```css interactive-example-choice
text-decoration: underline;
```

```css interactive-example-choice
text-decoration: underline dotted;
```

```css interactive-example-choice
text-decoration: underline dotted red;
```

```css interactive-example-choice
text-decoration: green wavy underline;
```

```css interactive-example-choice
text-decoration: underline overline #ff3028;
```

```html interactive-example
<section id="default-example">
  <p>
    I'd far rather be
    <span class="transition-all" id="example-element">happy than right</span>
    any day.
  </p>
</section>
```

```css interactive-example
p {
  font: 1.5em sans-serif;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)
- [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
- [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)

## Syntax

```css
text-decoration: underline;
text-decoration: overline red;
text-decoration: none;

/* Global values */
text-decoration: inherit;
text-decoration: initial;
text-decoration: revert;
text-decoration: revert-layer;
text-decoration: unset;
```

The `text-decoration` property is specified as one or more space-separated values representing the various longhand text-decoration properties.

### Values

- [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)
  - : Sets the kind of decoration used, such as `underline` or `line-through`.
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
  - : Sets the color of the decoration.
- [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
  - : Sets the style of the line used for the decoration, such as `solid`, `wavy`, or `dashed`.
- [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
  - : Sets the thickness of the line used for the decoration.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

## Examples

### Demonstration of text-decoration values

```css
.under {
  text-decoration: underline red;
}

.over {
  text-decoration: wavy overline lime;
}

.line {
  text-decoration: line-through;
}

.plain {
  text-decoration: none;
}

.underover {
  text-decoration: dashed underline overline;
}

.thick {
  text-decoration: solid underline purple 4px;
}

.blink {
  text-decoration: blink;
}
```

```html
<p class="under">This text has a line underneath it.</p>
<p class="over">This text has a line over it.</p>
<p class="line">This text has a line going through it.</p>
<p>
  This <a class="plain" href="#">link will not be underlined</a>, as links
  generally are by default. Be careful when removing the text decoration on
  anchors since users often depend on the underline to denote hyperlinks.
</p>
<p class="underover">This text has lines above <em>and</em> below it.</p>
<p class="thick">
  This text has a really thick purple underline in supporting browsers.
</p>
<p class="blink">
  This text might blink for you, depending on the browser you use.
</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration)

## See also

- The individual text-decoration properties are [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), and [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md).
- The [text-decoration-skip-ink](Web-CSS-Reference-Properties-text-decoration-skip-ink--118753128d.md), [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md), and [text-underline-position](Web-CSS-Reference-Properties-text-underline-position--8aab502cd2.md) properties also affect text-decoration, but are not included in the shorthand.
- The [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md) property controls the appearance of items in HTML [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) lists.
- SVG [text-decoration](../web-svg/Web-SVG-Reference-Attribute-text-decoration--280dd7b101.md) attribute
