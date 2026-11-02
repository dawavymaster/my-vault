---
title: MDN — CSS scrollbars styling
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scrollbars_styling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8a91a56ba571e8ec5369a60624bd17da38a86f9027cdfeac9dbf5eef8b27a37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — CSS scrollbars styling

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: scrollbar role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) · [`overflow-inline` CSS property](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md) · [`overflow-x` CSS property](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) · [`overflow-y` CSS property](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scrollbars_styling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scrollbars_styling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scrollbars_styling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-scrollbars/`

## Reference text

The **CSS scrollbars styling** module defines properties that you can use for visual styling of scrollbars. You can customize the scrollbar width as needed. You can also customize the scrollbar _track_ color (the background) and the scrollbar _thumb_ color (the draggable handle).

## Scrollbar styling in action

This example defines a thin scrollbar with a teal thumb and lighter teal track. To see the thumb, scroll the text. After the scrollbar is visible, hover over it to see the track.

```css hidden
.poem {
  width: 300px;
  height: 100px;
  border: 1px solid;
}
```

```css
.poem {
  overflow: scroll;
  scrollbar-color: #0b4f4a #5f9e98;
  scrollbar-width: thin;
}
```

```html hidden
<blockquote class="poem">
  <h3>A Small Needful Fact</h3>
  <pre>
Is that Eric Garner worked
for some time for the Parks and Rec.
Horticultural Department, which means,
perhaps, that with his very large hands,
perhaps, in all likelihood,
he put gently into the earth
some plants which, most likely,
some of them, in all likelihood,
continue to grow, continue
to do what such plants do, like house
and feed small and necessary creatures,
like being pleasant to touch and smell,
like converting sunlight
into food, like making it easier
for us to breathe.
</pre>
  <p>
    - <a href="https://onbeing.org/poetry/a-small-needful-fact/">Ross Gay</a>
  </p>
</blockquote>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scrollbars_styling)

> [!NOTE]
> When customizing scrollbars, ensure that the thumb and track have enough contrast with the surrounding background. Also ensure that the scrollbar hit area is large enough for people who use touch input.

## Reference

### CSS properties

- [scrollbar-width](Web-CSS-Reference-Properties-scrollbar-width--8d92951414.md)
- [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md)

## Related concepts

- [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block) CSS property
- [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md) CSS property
- [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) CSS property
- [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md) CSS property
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) CSS shorthand property
- [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) CSS property
- [scrollbar-gutter](Web-CSS-Reference-Properties-scrollbar-gutter--7d70e5dd33.md) CSS property
- [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) CSS property
- [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md) CSS shorthand property
- [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md) CSS shorthand property
- [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) CSS property
- [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md) CSS property
- [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) CSS property
- [::-webkit-scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-scrollbar) pseudo-element
- [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) glossary term
- [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) ARIA role

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scrollbars_styling)

## See also

- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md), [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md), [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
