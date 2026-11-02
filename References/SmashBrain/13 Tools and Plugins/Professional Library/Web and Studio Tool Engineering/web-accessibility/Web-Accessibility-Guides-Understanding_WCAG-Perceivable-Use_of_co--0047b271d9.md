---
title: MDN — Use of color
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Use_of_color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9d3f4ee0b9c89a2a38f041d6d6d7d954ac49e4bea83c1449a8d77205e580507
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — Use of color

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS and JavaScript accessibility best practices](../learn_web_development/Learn_web_development-Core-Accessibility-CSS_and_JavaScript--5a5d39edd2.md) · [Color contrast](Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Use_of_color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/perceivable/use_of_color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/guides/understanding_wcag/perceivable/use_of_color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

While [color contrast](Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) is often primarily an aesthetic choice, the _use of color_ on a website pertains to _using color to communicate information_. WCAG guideline 1.4.1 on the use of color requires that "color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element."

## Solution

Use another factor in addition to color to convey information. For example, to indicate form validation errors, you can change the labels of the relevant fields by another font attribute as well as by color. Icons and symbols should differ by shape as well as by color.

To accommodate users with color vision disorders ("color blindness"), be careful when using a "stoplight" color metaphor, with green indicating "good" values and red indicating "bad" values. Users with red-green color blindness have trouble distinguishing red and green, and so may not be able to tell these values apart. Using an additional factor to signal "good" vs. "bad" is necessary. Avoid pure red and green in this situation; a reddish-orange and a bluish-green are distinguishable by color blind users, while still conveying the cultural "good" and "bad" meanings to users with normal color vision. [Color contrast](Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) can be helpful in this context, as well, if one color is darker or lighter than the other.

## Related WCAG success criteria

- [1.4.1 Use of color (A)](https://w3c.github.io/wcag/guidelines/22/#use-of-color)
  - : Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element.

## See also

- [Understanding Success Criterion 1.4.1: Use of Color](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html)
- [Color contrast](Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md)
- [Color and color contrast](../learn_web_development/Learn_web_development-Core-Accessibility-CSS_and_JavaScript--5a5d39edd2.md) in the Accessibility tutorials
