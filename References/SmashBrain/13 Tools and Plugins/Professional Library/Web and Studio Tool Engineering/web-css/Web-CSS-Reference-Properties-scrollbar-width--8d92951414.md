---
title: MDN — `scrollbar-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa16c28a8556341eb1771609fd4b84c943fe578bf10a4c089c7d6dc8f92aa566
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 446
---

# MDN — `scrollbar-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Operable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) · [`scrollbar-color` CSS property](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md) · [`scrollbar-gutter` CSS property](Web-CSS-Reference-Properties-scrollbar-gutter--7d70e5dd33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scrollbar-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scrollbar-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.scrollbar-width`

## Reference text

The **`scrollbar-width`** property allows the author to set the desired thickness of an element's scrollbars when they are shown.

The purpose of the `scrollbar-width` is to optimize the space occupied by the scrollbar on a page or element; the purpose is not related to scrollbar aesthetics. The `scrollbar-width` predefined keyword values indicate to the user agent whether a normal or smaller scrollbar should be rendered. Avoid using `none`, as hiding a scrollbar negatively impacts [accessibility](#accessibility).

> [!NOTE]
> For elements that are scrollable only via programmatic means and not by direct user interaction, use the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property with a value of `hidden` rather than `scrollbar-width: none`.

> [!NOTE]
> Browsers ignore the non-standard [::-webkit-scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-scrollbar) family of pseudo-elements on any element whose _computed_ `scrollbar-width` value is anything other than `auto`.
> Unlike [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md), `scrollbar-width` is not inherited, so an ancestor's value doesn't affect its descendants.
> Setting `scrollbar-width: auto` on an element restores its `::-webkit-scrollbar-*` styling.
> See [Adding a fallback for scrollbar styles](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::-webkit-scrollbar#adding_a_fallback_for_scrollbar_styles).

## Syntax

```css
/* Keyword values */
scrollbar-width: auto;
scrollbar-width: thin;
scrollbar-width: none;

/* Global values */
scrollbar-width: inherit;
scrollbar-width: initial;
scrollbar-width: revert;
scrollbar-width: revert-layer;
scrollbar-width: unset;
```

### Values

- `auto`
  - : The default scrollbar width for the platform.
- `thin`
  - : A thin scrollbar width variant on platforms that provide that option, or a thinner scrollbar than the default platform scrollbar width.
- `none`
  - : No scrollbar shown, however the element will still be scrollable.

> [!NOTE]
> User Agents must apply any `scrollbar-width` value set on the root element to the viewport.

## Accessibility

Use this property with caution — setting `scrollbar-width` to `thin` or `none` can make content hard or impossible to scroll if the author does not provide an alternative scrolling mechanism. While swiping gestures or mouse wheels can enable scrolling on such content, some devices have no scroll alternative.

WCAG criterion 2.1.1 (Keyboard) has been in place for a long time to advise on basic keyboard accessibility, and this should include scrolling of content areas. And introduced in WCAG 2.1, criterion 2.5.5 (Target Size) advises that touch targets should be at least 44px in width and height (although the problem is compounded on high-resolution screens; thorough testing is advised).

- [MDN Understanding WCAG, Guideline 2.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [MDN Understanding WCAG, Guideline 2.5 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Understanding Success Criterion 2.1.1 | W3C Understanding WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/keyboard)
- [Understanding Success Criterion 2.5.5 | W3C Understanding WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)

## Examples

### Sizing overflow scrollbars

#### CSS

```css
.scroller {
  width: 300px;
  height: 100px;
  overflow-y: scroll;
  scrollbar-width: thin;
}
```

#### HTML

```html
<div class="scroller">
  Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
  daikon amaranth tatsoi tomatillo melon azuki bean garlic. Gumbo beet greens
  corn soko endive gumbo gourd. Parsley shallot courgette tatsoi pea sprouts
  fava bean collard greens dandelion okra wakame tomato. Dandelion cucumber
  earthnut pea peanut soko zucchini.
</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-width)

## See also

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) module
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [scrollbar-gutter](Web-CSS-Reference-Properties-scrollbar-gutter--7d70e5dd33.md)
- [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md)
