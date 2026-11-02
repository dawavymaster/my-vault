---
title: MDN — `:dir()` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2519d827d5c261c0e8ec5aa10ac708d5f20cf1e6737161aa8d38e53a35c8087
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — `:dir()` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`:lang()` CSS pseudo-class](Web-CSS-Reference-Selectors--lang--c810de4967.md) · [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [`dir` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_dir/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_dir/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.dir`

## Reference text

The **`:dir()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches elements based on the directionality of the text contained in them.

```css
/* Selects any element with right-to-left text */
:dir(rtl) {
  background-color: red;
}
```

The `:dir()` pseudo-class uses only the _semantic_ value of the directionality, i.e., the one defined in the document itself. It doesn't account for _styling_ directionality, i.e., the directionality set by CSS properties such as [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md).

> [!NOTE]
> Be aware that the behavior of the `:dir()` pseudo-class is not equivalent to the `[dir=…]` [attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md). The latter match the HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute, and ignore elements that lack it — even if they inherit a direction from their parent. (Similarly, `[dir=rtl]` and `[dir=ltr]` won't match the `auto` value.) In contrast, `:dir()` will match the value calculated by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), even if inherited.

> [!NOTE]
> In HTML, the direction is determined by the [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute. Other document types may have different methods.

## Syntax

```css-nolint
:dir([ltr | rtl]) {
  /* ... */
}
```

### Parameters

The `:dir()` pseudo-class requires one parameter, representing the text directionality you want to target.

- `ltr`
  - : Target left-to-right elements.
- `rtl`
  - : Target right-to-left elements.

## Examples

### HTML

```html
<div dir="rtl">
  <span>test1</span>
  <div dir="ltr">
    test2
    <div dir="auto">עִבְרִית</div>
  </div>
</div>
```

### CSS

```css
:dir(ltr) {
  background-color: yellow;
}

:dir(rtl) {
  background-color: powderblue;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:dir)

## See also

- Language-related pseudo-classes: [:lang](Web-CSS-Reference-Selectors--lang--c810de4967.md)
- HTML [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute
- HTML [`translate`](../web-html/Web-HTML-Reference-Global_attributes-translate--0da16d885a.md) attribute
