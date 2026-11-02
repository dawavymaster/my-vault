---
title: MDN — Baseline (compatibility)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9f1bfdcdd26dfb495ecec3c4e8b2c8db6f7e37382f88a530646ef42df3dd9c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 352
---

# MDN — Baseline (compatibility)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Testing](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/baseline/compatibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/baseline/compatibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Baseline** identifies the availability of web platform features across popular browsers, including APIs, CSS properties, and JavaScript syntax. Baseline describes web features as being either widely available or newly available. Features that do not meet the Baseline criteria are said to have limited availability.

Baseline considers support in the following browsers:

- Apple Safari (iOS)
- Apple Safari (macOS)
- Google Chrome (Android)
- Google Chrome (desktop)
- Microsoft Edge (desktop)
- Mozilla Firefox (Android)
- Mozilla Firefox (desktop)

Baseline is a summary of browser support. It is not a substitute for accessibility, usability, performance, security, or other testing. Baseline may not tell you if a feature works with:

- Older devices and browser releases
- Browsers not covered by the Baseline definition, such as operating system web views
- Assistive technology, such as screen readers.

## Baseline badges

[Source image: Green widget with the checkmark: Baseline, widely available. Four browsers logos, all with checkmarks.](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility/widely.png)

Features listed as **widely available** have a consistent history of support in each of the Baseline browsers for at least 2.5 years.

[Source image: Blue widget with the checkmark: Baseline 2022, newly available. Four browsers' logos, all with checkmarks.](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility/newly.png)

Features listed as **newly available** work in at least the latest stable version of each of the Baseline browsers, but may not work with older browsers and devices.

[Source image: Gray widget with the cross: Limited availability. Four browsers' logos, two with checkmarks, two with crosses.](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility/limited.png)

Features listed with **limited availability** are _not_ yet available in all browsers.

[Source image: Gray widget with a dotted diamond: Deprecated. Four browsers' logos, all with checkmarks.](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility/deprecated.png)

Features listed with **deprecated** may be available in one or more browsers, but should not be used in development.

[Source image: Red widget with a cross: Deprecated to be removed. Four browsers' logos, two with checkmarks, two with crosses.](https://developer.mozilla.org/en-US/docs/Glossary/Baseline/Compatibility/removed.png)

Features listed with **deprecated to be removed** may be available in one or more browsers, but are due to be removed and should not be used in development.

## See also

- [Testing](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md)
- [web-platform-dx/web-features repository](https://github.com/web-platform-dx/web-features)
- [W3C WebDX Community Group](https://www.w3.org/community/webdx/)
- [mdn/browser-compat-data repository](https://github.com/mdn/browser-compat-data)
- [caniuse.com](https://caniuse.com/)
- [a11ysupport.io](https://a11ysupport.io/)
