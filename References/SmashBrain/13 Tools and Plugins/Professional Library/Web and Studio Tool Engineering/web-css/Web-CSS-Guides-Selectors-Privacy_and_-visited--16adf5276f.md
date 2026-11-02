---
title: MDN — Privacy and the :visited selector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Privacy_and_:visited
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68b006a170edd66523cfca20b5d2512d959b275e90cc4782e9b8bbe9a80b9773
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — Privacy and the :visited selector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: querySelector() method](../web-api/Web-API-Element-querySelector--c6f3d1849d.md) · [Window: getComputedStyle() method](../web-api/Web-API-Window-getComputedStyle--102473702f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`border-color` CSS property](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Privacy_and_:visited) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/privacy_and__colon_visited/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/privacy_and__colon_visited/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Originally, the [CSS](Web-CSS--2f6ea8623d.md) [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md) selector was a privacy and security risk. With a little bit of JavaScript, websites could uncover a user's browsing history and figure out what sites the user had visited. This was done using methods like [window.getComputedStyle](../web-api/Web-API-Window-getComputedStyle--102473702f.md) and other techniques. This process was quick, enabling websites to not only determine where the user had been on the web, but also to guess a lot of information about the user's identity.

To mitigate this privacy concern, browsers limit the amount of information that can be obtained from visited links.

## Little white lies

To preserve users' privacy, browsers lie to web applications under certain circumstances:

- The `window.getComputedStyle` method and similar functions, such as [element.querySelector](../web-api/Web-API-Element-querySelector--c6f3d1849d.md), always return values indicating that a user has never visited any of the links on a page.
- When using a sibling selector, such as `:visited + span`, the adjacent element (`span` in this example) is styled as though the link were unvisited.
- In rare scenarios, if you're using nested link elements and the element being matched is different from the link whose presence in history is being tested, the element will be rendered as though the link were unvisited.

## Limits to visited link styles

You can style visited links, but there are limits to which styles you can use. Only the following styles can be applied to visited links:

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) (and its sub-properties)
- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color)
- Color parts of the [fill](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md) and [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attributes

In addition, even for the styles mentioned above, transparency differences between unvisited and visited links are not applied. This restriction prevents the use of the `alpha` parameter in various [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) functions or the [`transparent`](Web-CSS-Reference-Values-named-color--b3c5a26326.md) keyword to distinguish between the two states.

Here is an example of how to use styles with the aforementioned restrictions:

```css
:link {
  outline: 1px dotted blue;
  background-color: white;
  /* The default value of `background-color` is `transparent`. You need to
     specify a different value, otherwise changes on `:visited` won't apply. */
}

:visited {
  outline-color: orange; /* Visited links have an orange outline */
  background-color: green; /* Visited links have a green background */
  color: yellow; /* Visited links have yellow colored text */
}
```

## Impact on web developers

You may want to consider the following when developing sites:

- Changing [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) values based on a link's visited state will not work since only colors can be used to style visited links.
- Colors that are otherwise transparent will not apply when styled via a `:visited` selector.

## See also

- [Preventing attacks on a user's history through CSS `:visited` selectors](https://dbaron.org/mozilla/visited-privacy) (2010)
