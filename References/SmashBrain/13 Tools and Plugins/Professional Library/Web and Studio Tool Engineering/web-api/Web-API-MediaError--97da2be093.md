---
title: MDN — MediaError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 357d9b6a7b6d0cba89cfbc21b6cb8ded1aed43999382657b7e014b073204491e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — MediaError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaError: code property](Web-API-MediaError-code--9cc5e0dc41.md) · [MediaError: message property](Web-API-MediaError-message--ebd86674e1.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaError`

## Reference text

The **`MediaError`** interface represents an error which occurred while handling media in an HTML media element based on [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), such as [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md).

A `MediaError` object describes the error in general terms using a numeric `code` categorizing the kind of error, and a `message`, which provides specific diagnostics about what went wrong.

## Instance properties

_This interface doesn't inherit any properties._

- [MediaError.code](Web-API-MediaError-code--9cc5e0dc41.md) *[read-only]*
  - : A number which represents [the general type of error that occurred](Web-API-MediaError-code--9cc5e0dc41.md).
- [MediaError.message](Web-API-MediaError-message--ebd86674e1.md) *[read-only]*
  - : A human-readable string which provides _specific diagnostic information_ to help the reader understand the error condition which occurred; specifically, it isn't a summary of what the error code means, but actual diagnostic information to help in understanding what exactly went wrong. This text and its format is not defined by the specification and will vary from one [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) to another. If no diagnostics are available, or no explanation can be provided, this value is an empty string (`""`).

## Instance methods

_This interface doesn't implement or inherit any methods, and has none of its own._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError)

## See also

- [HTMLMediaElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error)
