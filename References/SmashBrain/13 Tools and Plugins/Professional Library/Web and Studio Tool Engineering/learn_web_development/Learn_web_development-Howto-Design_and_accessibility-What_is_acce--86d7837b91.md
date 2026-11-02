---
title: MDN — What is accessibility?
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Design_and_accessibility/What_is_accessibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4406f2f30055445e083cfa403fd832609b9f112f8455ebea96b0aa53aa298a86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 543
---

# MDN — What is accessibility?

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML images](Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md) · [How can we design for all types of users?](Learn_web_development-Howto-Design_and_accessibility-Design_for_a--1ec7dd42bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Design_and_accessibility/What_is_accessibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/design_and_accessibility/what_is_accessibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/design_and_accessibility/what_is_accessibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

This article introduces the basic concepts behind web accessibility.

<table class="standard-table">
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>Learn what accessibility is and why it matters.</td>
    </tr>
  </tbody>
</table>

## Summary

Because of physical or technical limitations, maybe your visitors can't experience your website the way you hoped. In this article we give general accessibility principles and explain a few rules.

## Dig deeper

### Accessibility: general principles

We might associate accessibility at first with negative limitations. This building has to be accessible, so it must follow these regulations for door width and toilet size and elevator placement.

That's a narrow way to think of accessibility. Think of it as a wonderful way to empower people and serve more customers. What can the people in Brazil do with your English website? Can the people with smartphones browse a heavy, cluttered website designed for a large desktop monitor and unlimited bandwidth? They'll go somewhere else. In general, _we must think about our product from the viewpoints of all our target customers, and adapt accordingly._ Hence accessibility.

### Web accessibility

In the specific context of the web, accessibility means that anyone can benefit from your content, regardless of disability, location, technical limitations, or other circumstances.

Let's consider video:

- Hearing impairment
  - : How does a hearing-impaired person benefit from a video? You have to provide subtitles — or even better, a full text transcript.

    Also, make sure people can adjust the volume to accommodate their unique needs.

- Visual impairment
  - : Again, provide a text transcript that a user can consult without needing to play the video, and an audio-description (an off-screen voice that describes what is happening in the video).
- Pausing capacity
  - : Users may have trouble understanding someone in a video. Let them pause the video to read the subtitles or process the information.
- Keyboard capacity
  - : Let the user tab into/out of a video, play it, and pause it without being trapped in it.

#### The basics of Web accessibility

A few necessities for basic Web accessibility include:

- Whenever your site needs an image to convey meaning, include text as an alternative for visually-challenged users or those with slow connections.
- Make sure all users can operate graphical interfaces (like unfolding menus) solely with a keyboard (e.g., with Tab and the Return key).
- Provide an attribute explicitly specifying your content's language, so that screen readers read your text properly.
- Make sure that a user can navigate to all widgets on a page solely with the keyboard, without getting trapped. (At least let them Tab in and out.)

And that's just the beginning.

### Accessibility champions

Since 1999, the [W3C](https://developer.mozilla.org/en-US/docs/Glossary/W3C) has operated a working group called the [Web Accessibility Initiative](https://developer.mozilla.org/en-US/docs/Glossary/WAI) (WAI) promoting accessibility through guidelines, support material, and international resources.

## More details

Please refer to:

- [Wikipedia article](https://en.wikipedia.org/wiki/Accessibility) about accessibility
- [WAI (W3C's Web Accessibility Initiative)](https://www.w3.org/WAI/)

## Next steps

Accessibility can impact both a website's design and technical structure.

- From a design point of view, we suggest learning about [designing for all types of users](Learn_web_development-Howto-Design_and_accessibility-Design_for_a--1ec7dd42bd.md).
- If the technical side interests you more, you could learn how to [embed images in webpages](Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md).
