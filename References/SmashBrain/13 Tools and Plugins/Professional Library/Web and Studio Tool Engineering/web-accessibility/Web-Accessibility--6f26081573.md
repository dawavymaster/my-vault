---
title: MDN — Accessibility
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d599b733f7a1f02429e102a5a8c5684de7b5578143a1756b34c0ab4fc9381d97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1110
---

# MDN — Accessibility

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility on the web](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) · [CSS and JavaScript accessibility best practices](../learn_web_development/Learn_web_development-Core-Accessibility-CSS_and_JavaScript--5a5d39edd2.md) · [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) · [Mobile accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-Mobile--729f2733a2.md) · [Accessible multimedia](../learn_web_development/Learn_web_development-Core-Accessibility-Multimedia--a0d186a973.md) · [Accessibility tooling and assistive technology](../learn_web_development/Learn_web_development-Core-Accessibility-Tooling--6afc9c6782.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**Accessibility** (often abbreviated to **A11y** — as in, "a", then 11 characters, and then "y") in web development means enabling as many people as possible to use websites, even when those people's abilities are limited in some way.

For many people, technology makes things easier. For people with disabilities, technology makes things possible. Accessibility means developing content to be as accessible as possible, no matter an individual's physical and cognitive abilities and how they access the web.

> **The Web is fundamentally designed to work for all people**, whatever their hardware, software, language, location, or ability.
> When the Web meets this goal, it is accessible to people with a diverse range of hearing, movement, sight, and cognitive ability. \
> – ([W3C - Accessibility](https://www.w3.org/standards/webdesign/accessibility))

## Beginner's tutorials

Our learn web development [Accessibility module](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) contains modern, up-to-date tutorials covering accessibility fundamentals.

- [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md)
  - : This article starts off the module with a good look at what accessibility is — this includes what groups of people we need to consider and why, what tools different people use to interact with the web, and how we can make accessibility part of our web development workflow.
- [Accessibility tooling and assistive technology](../learn_web_development/Learn_web_development-Core-Accessibility-Tooling--6afc9c6782.md)
  - : Next we turn our attention to accessibility tooling, providing information on the kinds of tools you can use to help solve accessibility issues, and the assistive technologies used by people with disabilities as they browse the web. You'll be using these tools throughout subsequent articles.
- [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md)
  - : A great deal of web content can be made accessible just by making sure the correct HTML elements are always used for the correct purpose. This article looks in detail at how HTML can be used to ensure maximum accessibility.
- [CSS and JavaScript accessibility best practices](../learn_web_development/Learn_web_development-Core-Accessibility-CSS_and_JavaScript--5a5d39edd2.md)
  - : CSS and JavaScript, when used properly, also have the potential to allow for accessible web experiences, but if misused they can significantly harm accessibility. This article outlines some CSS and JavaScript best practices that should be considered to ensure that even complex content is as accessible as possible.
- [WAI-ARIA basics](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md)
  - : Following on from the previous article, sometimes making complex UI controls that involve unsemantic HTML and dynamic JavaScript-updated content can be difficult. WAI-ARIA is a technology that can help with such problems by adding in further semantics that browsers and assistive technologies can recognize and use to let users know what is going on. Here we'll show how to use it at a basic level to improve accessibility.
- [Accessible multimedia](../learn_web_development/Learn_web_development-Core-Accessibility-Multimedia--a0d186a973.md)
  - : Another category of content that can create accessibility problems is multimedia — video, audio, and image content need to be given proper textual alternatives, so they can be understood by assistive technologies and their users. This article shows how.
- [Mobile accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-Mobile--729f2733a2.md)
  - : With web access on mobile devices being so popular, and popular platforms such as iOS and Android having fully-fledged accessibility tools, it is important to consider the accessibility of your web content on these platforms. This article looks at mobile-specific accessibility considerations.

## Accessibility guides

The [Accessibility guides](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides) cover authoring principles, WCAG compliance, accessible widgets and navigation, mobile accessibility, and other key topics that will help you understand why accessibility is crucial for the web and how to improve it in your projects.

- [Accessibility information for web authors](Web-Accessibility-Guides-Information_for_Web_authors--96214750f3.md)
  - : This document lists guidelines and regulations, how-to's, and tools for checking and repairing accessibility problems with websites.
- [Personalization to help browse safely](Web-Accessibility-Guides-Browsing_safely--88c03f49fd.md)
  - : This article discusses making web content accessible for those with vestibular disorders, and those who support them, by taking advantage of personalization and accessibility settings built into the operating systems.
- [Accessible web applications and widgets](Web-Accessibility-Guides-Accessible_web_applications_and_widgets--f5cb9788e8.md)
  - : Most JavaScript libraries offer a library of client-side widgets that mimic the behavior of familiar desktop interfaces.
    While this results in a widget that looks like its desktop counterpart, there usually isn't enough semantic information in the markup to be usable by an assistive technology.
    This document describes techniques to improve accessibility of such widgets.
- [Keyboard-navigable JavaScript widgets](Web-Accessibility-Guides-Keyboard-navigable_JavaScript_widgets--cca2ce9588.md)
  - : Until now, web developers who wanted to make their styled `<div>` and `<span>` based widgets accessible have lacked proper techniques.
    **Keyboard accessibility** is part of the minimum accessibility requirements, which a developer should be aware of.
    This document describes techniques to make JavaScript widgets accessible with the keyboard.
- [Mobile accessibility checklist](Web-Accessibility-Guides-Mobile_accessibility_checklist--21377e48b1.md)
  - : This document provides a concise checklist of accessibility requirements for mobile app developers.
- [Understanding the Web Content Accessibility Guidelines (WCAG)](Web-Accessibility-Guides-Understanding_WCAG--ff643a10b3.md)
  - : A set of articles that provide quick explanations to help you understand the steps that need to be taken to conform to the recommendations outlined in the Web Content Accessibility Guidelines (WCAG).
- [Cognitive accessibility](Web-Accessibility-Guides-Cognitive_accessibility--61fef2156b.md)
  - : Cognitive accessibility covers accessibility considerations for people with cognition and learning disabilities.
    This document introduces cognitive accessibility and improving accessibility of the web for people with cognitive and learning differences.
- [Accessibility and spatial patterns](Web-Accessibility-Guides-Accessibility_and_Spatial_Patterns--7eb9a7c87f.md)
  - : This document describes visual patterns that can induce physical symptoms in people who have photosensitive epilepsy, vestibular disorders, or other perceptual issues.
- [Web Accessibility: Understanding Colors and Luminance](Web-Accessibility-Guides-Colors_and_Luminance--79b0eeda70.md)
  - : While understanding color, luminance, and saturation is important for design and readability for all sighted users, they are essential for those with reduced vision and color-deficient vision and those with specific neurological, cognitive, and other impairments.
- [Web accessibility for seizures and physical reactions](Web-Accessibility-Guides-Seizure_disorders--edc2fdd8a6.md)
  - : Some types of visual web content can induce seizures in people with certain brain disorders.
    This article helps you understand the types of content that can be problematic and find tools and strategies to help you avoid them.
- [ARIA](Web-Accessibility-ARIA--70c33c22de.md)
  - : This is a collection of articles to learn how to use Accessible Rich Internet Applications (ARIA) to make your HTML documents more accessible.

## References

- [ARIA reference](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference)
  - : Reference documentation for Accessible Rich Internet Applications (ARIA) attributes and roles.

## See also

- [Developer guides](https://developer.mozilla.org/en-US/docs/MDN/Guides)
- [WAI Interest Group](https://www.w3.org/WAI/about/groups/waiig/)
