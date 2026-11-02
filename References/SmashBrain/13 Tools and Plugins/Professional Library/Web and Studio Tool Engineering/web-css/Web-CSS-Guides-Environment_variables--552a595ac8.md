---
title: MDN — CSS environment variables
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Environment_variables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e75a7a2082134d0076a3120adc024827d0b392836bdace9f094a88eb78218e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — CSS environment variables

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VirtualKeyboard](../web-api/Web-API-VirtualKeyboard--50a87a5fe6.md) · [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) · [Using environment variables](Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [CSS properties and values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Environment_variables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/environment_variables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/environment_variables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-env-1`

## Reference text

The **CSS environment variables** module defines the concept of environment variables and the [env](Web-CSS-Reference-Values-env--659414c4d2.md) function. Environment variables work similarly to [custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) and the [var](Web-CSS-Reference-Values-var--5d74ca948d.md) function, except that they are globally defined; they are global variables scoped to the entire document. They are user agent values, provided by the browser or operating system, you can access using the [env](Web-CSS-Reference-Values-env--659414c4d2.md) function enabling you to adapt your styles to the user's device or context.

Environment variables provide values that can be used on the page based on information the user agent has access to, such as the size of the titlebar, dynamic keyboard, and safe area insets. Safe area insets define a rectangle that is guaranteed to be visible on non-rectangular displays, based on its distance from the edges of the viewport. You can include the user-agent sizes in your styles, enabling you to modify the layout of essential content based on the available space inside the safe area rectangle, next to a visible dynamic keyboard, or adjacent to a visible title bar.

## Reference

### Functions

- [env](Web-CSS-Reference-Values-env--659414c4d2.md)

### Data types

- [`<environment-variable-name>`](Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md)

## Guides

- [Using environment variables](Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md)
  - : An overview of what environment variables are, browser-defined environment variables, and how to use the `env()` function.

## Related concepts

- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [custom properties](Web-CSS-Reference-Properties--bc5a3da729.md)
- [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
- [VirtualKeyboard](../web-api/Web-API-VirtualKeyboard--50a87a5fe6.md) interface
- [`display_override`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-display_override--f3784c89e5.md) manifest field
  [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md) and [WindowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/WindowControlsOverlay) interface

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Environment_variables)

## See also

- [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) guide
- [CSS properties and values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) module
- [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module
