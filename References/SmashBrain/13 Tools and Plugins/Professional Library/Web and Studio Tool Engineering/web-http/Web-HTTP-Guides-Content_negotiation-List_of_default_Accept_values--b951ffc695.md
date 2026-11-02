---
title: MDN — List of default Accept values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation/List_of_default_Accept_values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b5da29aedce9eb2a73454959bcd1c9e13ceb9e42a7345d93ecbfc04fb9cd84a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 831
---

# MDN — List of default Accept values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation/List_of_default_Accept_values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/content_negotiation/list_of_default_accept_values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/content_negotiation/list_of_default_accept_values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This article documents the default values for the HTTP [`Accept`](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header for specific inputs and browser versions.

## Default values

These are the values sent when the context doesn't give better information.
Note that all browsers add the `*/*` MIME Type to cover all cases.
This is typically used for requests initiated via the address bar of a browser, or via an HTML [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element.

| User Agent                 | Value                                                                                                                                     |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Firefox 132 and later [1]  | `text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8`                                                                         |
| Firefox 128 to 131         | `text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/png,image/svg+xml,*/*;q=0.8`                           |
| Firefox 92 to 127          | `text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8`                                                   |
| Firefox 72 to 91 [2]       | `text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8`                                                              |
| Firefox 66 to 71 [2]       | `text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8`                                                                         |
| Firefox 65 [2]             | `text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8`                                                              |
| Firefox 64 and earlier [2] | `text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8`                                                                         |
| Safari 13.1 to 18.1+ [4]   | `text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8`                                                                         |
| Chrome 131+ [4]            | `text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7` |
| Safari, Chrome [4]         | `text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8`                                                   |
| Safari 5 [3]               | `text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8`                                                                         |
| Edge                       | `text/html, application/xhtml+xml, image/jxr, */*`                                                                                        |
| Opera                      | `text/html, application/xml;q=0.9, application/xhtml+xml, image/png, image/webp, image/jpeg, image/gif, image/x-xbitmap, */*;q=0.1`       |

\[1] The value can be set to an arbitrary string using the `network.http.accept` preference (`about:config`).

\[2] The value can be set to an arbitrary string using the [`network.http.accept.default`](https://kb.mozillazine.org/Network.http.accept.default) preference (`about:config`).

\[3] This is an improvement over earlier `Accept` headers as it no longer ranks `image/png` above `text/html`.

\[4] Rechecked and added values for Safari 13.1 to 18.1 and Chrome 131. Values may have changed before specified versions.

## Values for an image

When requesting an image, like through an HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, user-agent often sets a specific list of media types to be welcomed.

| User Agent                     | Value                                                                             |
| ------------------------------ | --------------------------------------------------------------------------------- |
| Firefox 158 and later [1]      | `image/avif,image/jxl,image/webp,image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5` |
| Firefox 128 to 157 [1]         | `image/avif,image/webp,image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5`           |
| Firefox 92 to 127 [1]          | `image/avif,image/webp,*/*`                                                       |
| Firefox 65 to 91 [1]           | `image/webp,*/*`                                                                  |
| Firefox 47 to 63 [1]           | `*/*`                                                                             |
| Firefox prior to 47 [1]        | `image/png,image/*;q=0.8,*/*;q=0.5`                                               |
| Safari (since Mac OS Big Sur)  | `image/webp,image/png,image/svg+xml,image/*;q=0.8,video/*;q=0.8,*/*;q=0.5`        |
| Safari (before Mac OS Big Sur) | `image/png,image/svg+xml,image/*;q=0.8,video/*;q=0.8,*/*;q=0.5`                   |
| Chrome and Edge 121 and later  | `image/avif,image/webp,image/apng,image/*,*/*;q=0.8`                              |

\[1] The value can be set to an arbitrary string using the `image.http.accept` parameter (_[source](https://searchfox.org/firefox-main/search?q=image.http.accept)_).

## Values for a video

When a video is requested, via the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML element, most browsers use specific values.

| User Agent               | Value                                                                              |
| ------------------------ | ---------------------------------------------------------------------------------- |
| Firefox 3.6 and later    | `video/webm,video/ogg,video/*;q=0.9,application/ogg;q=0.7,audio/*;q=0.6,*/*;q=0.5` |
| Firefox earlier than 3.6 | _no support for [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)_                                          |
| Chrome                   | `*/*`                                                                              |

## Values for audio resources

When an audio file is requested, like via the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) HTML element, most browsers use specific values.

| User Agent                | Value                                                                                        |
| ------------------------- | -------------------------------------------------------------------------------------------- |
| Firefox 3.6 and later [1] | `audio/webm,audio/ogg,audio/wav,audio/*;q=0.9,application/ogg;q=0.7,video/*;q=0.6,*/*;q=0.5` |
| Safari, Chrome            | `*/*`                                                                                        |

\[1] See [bug 489071](https://bugzil.la/489071).

## Values for scripts

When a script is requested, like via the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) HTML element, some browsers use specific values.

| User Agent     | Value |
| -------------- | ----- |
| Firefox [1]    | `*/*` |
| Safari, Chrome | `*/*` |

\[1] See [bug 170789](https://bugzil.la/170789).

## Values for a CSS stylesheet

When a CSS stylesheet is requested, via the `<link rel="stylesheet">` HTML element, most browsers use specific values.

| User Agent     | Value                                                                                                                               |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Firefox 4 [1]  | `text/css,*/*;q=0.1`                                                                                                                |
| Safari, Chrome | `text/css,*/*;q=0.1`                                                                                                                |
| Opera 11.10    | `text/html, application/xml;q=0.9, application/xhtml+xml, image/png, image/webp, image/jpeg, image/gif, image/x-xbitmap, */*;q=0.1` |
| Konqueror 4.6  | `text/css,*/*;q=0.1`                                                                                                                |

\[1] See [bug 170789](https://bugzil.la/170789).

## See also

- [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
