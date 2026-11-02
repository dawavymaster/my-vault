---
title: MDN — `::marker` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8d8b7a14a747f817b00856aa29bcdf3efc5713fc1616733aede08af977930cc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — `::marker` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_marker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_marker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.marker`

## Reference text

The **`::marker`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) selects the marker box of a list item, which typically contains a bullet or number. It works on any element or pseudo-element set to [`display: list-item`](Web-CSS-Reference-Properties-display--50b77cc262.md), such as the [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) and [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md) elements.

[MDN InteractiveExample — CSS Demo: ::marker](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker)

```css interactive-example
li::marker {
  content: "✝ ";
  font-size: 1.2em;
}
```

```html interactive-example
<p>Group known as Mercury Seven:</p>
<ul>
  <li>Malcolm Scott Carpenter</li>
  <li>Leroy Gordon (Gordo) Cooper Jr.</li>
  <li>John Herschel Glenn Jr.</li>
  <li>Virgil Ivan (Gus) Grissom</li>
  <li>Walter Marty (Wally) Schirra Jr.</li>
  <li>Alan Bartlett Shepard Jr.</li>
  <li>Donald Kent (Deke) Slayton</li>
</ul>
```

## Allowable properties

The `::marker` pseudo-element supports a limited number of CSS properties, including:

- All [animation](Web-CSS-Guides-Animations--e40e6db0ad.md) and [transition](Web-CSS-Guides-Transitions--20447be368.md) properties
- All [font properties](Web-CSS-Guides-Fonts--8c2bae9eac.md)
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md), [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md), and [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md)
- [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md)
- [text-combine-upright](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md), [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md), and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md)
- [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)

> [!NOTE]
> The specification states that additional CSS properties may be supported in the future.

## Syntax

```css
::marker {
  /* ... */
}
```

## Examples

### HTML

```html
<ul>
  <li>Peaches</li>
  <li>Apples</li>
  <li>Plums</li>
</ul>
```

### CSS

```css
ul li::marker {
  color: red;
  font-size: 1.5em;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker)

## See also

- HTML elements that have marker boxes by default: [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md), [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md), [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md)
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
