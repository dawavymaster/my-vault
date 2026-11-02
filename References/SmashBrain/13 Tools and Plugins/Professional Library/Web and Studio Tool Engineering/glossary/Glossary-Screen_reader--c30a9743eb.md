---
title: MDN — Screen reader
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Screen_reader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 428067c73ae66eb60bb7b386b6df03cbbead2285ed8c11a07712d58cb0d0f6f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — Screen reader

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility on the web](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) · [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md) · [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Screen_reader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/screen_reader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/screen_reader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Screen readers are software applications that attempt to convey what is seen on a screen display in a non-visual way, usually as text to speech, but also into braille or sound icons. Screen readers are essential to people who are visually impaired, illiterate, or have a learning disability. There are some browser extension screen readers, but most screen readers operate system-wide for all user applications, not just the browser.

In terms of web [accessibility](https://developer.mozilla.org/en-US/docs/Glossary/accessibility), most user agents provide an accessibility object model and screen readers interact with dedicated accessibility APIs, using various operating system features and employing hooking techniques.

## Common screen readers

### VoiceOver

iOS and macOS comes with VoiceOver, a built-in screen reader. To access VoiceOver on macOS, go to System Settings > Accessibility > VoiceOver. You can also toggle VoiceOver on and off with fn + Command + F5. VoiceOver both reads aloud and displays content. The content read aloud is displayed in a dark gray box.

VoiceOver can also be used with commands shortcuts. See [VoiceOver general commands on Mac](https://support.apple.com/en-sg/guide/voiceover/cpvokys01/mac) for a complete list.

See [VoiceOver User Guide for Mac](https://support.apple.com/guide/voiceover/welcome/mac) and [Use VoiceOver in apps on iPhone](https://support.apple.com/guide/iphone/use-voiceover-in-apps-iphe4ee74be8/ios) for more information.

### Narrator

Narrator is a screen-reading application that's built into Windows 10 and Windows 11.

See [Complete guide to Narrator](https://support.microsoft.com/en-us/accessibility/windows/narrator/complete-guide-to-narrator).

### ChromeVox

Chromebooks have a built-in screen reader called ChromeVox, which enables people with visual impairments to use the Chrome operating system.

See [ChromeVox screen reader](https://support.google.com/accessibility/answer/7031755) for more information.

## See also

- [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md)
- [Learn accessibility](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md)
- [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md)
- Related glossary terms:
  - [Accessibility](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility)
  - [ARIA](https://developer.mozilla.org/en-US/docs/Glossary/ARIA)
