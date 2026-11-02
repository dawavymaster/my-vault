---
title: MDN — blink element (<blink> tag)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/blink_element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f96dc7d3c11abebbaefb398301bc860845b5a1b17e48725a25583089c02a6f69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — blink element (<blink> tag)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cognitive accessibility](../web-accessibility/Web-Accessibility-Guides-Cognitive_accessibility--61fef2156b.md) · [Web accessibility for seizures and physical reactions](../web-accessibility/Web-Accessibility-Guides-Seizure_disorders--edc2fdd8a6.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) · [`text-decoration-line` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/blink_element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/blink_element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/blink_element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **`<blink>` element** (blink tag) is an obsolete HTML feature no longer supported by web browsers and no longer documented on MDN. It was used to make text content blink on and off (flash) continually.

The `<blink>` element was used like this:

```html example-bad
<blink>In ancient browsers, I may have blinked</blink>
```

## Brief history

In the early days of the web (the early- to mid-90s), there were not many features available for styling web pages. The [CSS](../web-css/Web-CSS--2f6ea8623d.md) specification (version 1) was first released in 1996 and not adopted consistently by browsers until much later. Before CSS, browsers experimented with several features to make particular text sections stand out and grab the user's attention. The `<blink>` element was one of these, introduced in early versions of [Netscape Navigator](https://developer.mozilla.org/en-US/docs/Glossary/Netscape_Navigator); [Internet Explorer's](https://developer.mozilla.org/en-US/docs/Glossary/Microsoft_Internet_Explorer) [marquee](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/marquee) element was another.

The `<blink>` element was apparently created after a conversation in a bar in Mountain View between Netscape engineer [Lou Montulli](https://en.wikipedia.org/wiki/Lou_Montulli) and colleagues. When he went into the office the next morning, he found that one of his fellow engineers had stayed up all night and implemented it ([read the story here](https://web.archive.org/web/20220331020029/http://www.montulli.org/theoriginofthe%3Cblink%3Etag)).

While initially popular, `<blink>` became much maligned because of overuse; many people found it annoying. More importantly, it degrades readability and can be particularly problematic for users with visual impairments or [cognitive disorders](../web-accessibility/Web-Accessibility-Guides-Cognitive_accessibility--61fef2156b.md) such as epilepsy or ADHD. It can be disorienting or, in the worst cases, even [trigger seizures](../web-accessibility/Web-Accessibility-Guides-Seizure_disorders--edc2fdd8a6.md).

`<blink>` was never properly specified and never achieved significant cross-browser support. It can be considered a piece of web history.

## Alternatives

- The CSS [text-decoration-line](../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) property has a `blink` value that should have the same effect, but most modern browsers ignore it.
- The JavaScript [String.blink()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/blink) method wraps a text string in `<blink></blink>` tags but, as discussed earlier, this element is no longer supported anywhere.
- [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) could still be used to create blinking text. However, you should avoid blinking text on web pages for the reasons discussed above.

## See also

- [Blink element](https://en.wikipedia.org/wiki/Blink_element) on Wikipedia
- [WCAG 2.2.2: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG21/Understanding/pause-stop-hide)
- [WCAG 2.3.1: Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold)
