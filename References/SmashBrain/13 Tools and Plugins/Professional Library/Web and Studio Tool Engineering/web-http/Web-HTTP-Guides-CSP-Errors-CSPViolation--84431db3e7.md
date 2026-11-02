---
title: 'MDN — Content Security Policy: The page''s settings blocked the loading of
  a resource: xyz'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP/Errors/CSPViolation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21e57d24ea4ebdfe04f7c34bd98b8c809e5904ee9da59264c2a552f2f42b48ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — Content Security Policy: The page's settings blocked the loading of a resource: xyz

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md) · [Content Security Policy errors and warnings](Web-HTTP-Guides-CSP-Errors--81dcd68020.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy-Report-Only header](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP/Errors/CSPViolation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/csp/errors/cspviolation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/csp/errors/cspviolation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The warning "Content Security Policy: The page's settings blocked the loading of a resource: xyz" occurs when the page's CSP configuration given by `xyz` prevents the resource from being loaded into the document's context.

## Message

### Firefox

`Content Security Policy: The pages settings blocked the loading of a resource: xyz`

with:

- `xyz`
  - : The name of the CSP directive that blocked the resource. This may be expressed as either just the name of the directive, or as the entire policy directive string.
- `uvw`
  - : Text that provides information that may help you resolve the problem, potentially including specific changes you might make to the CSP configuration.

### Chrome

- `Refused to apply inline style because it violates the following Content Security Policy Directive: "xyz". uvw.`
- `Refused to execute inline script because it violates the following Content Security Policy directive: "xyz". uvw.`
- `Refused to run the JavaScript URL because it violates the following Content Security Policy directive: "xyz". uvw.`
- `Refused to execute inline event handler because it violates the following Content Security Policy directive: "xyz". uvw.`

with:

- `xyz`
  - : The name of the CSP directive that blocked the resource. This may be expressed as either just the name of the directive, or as the entire policy directive string.
- `uvw`
  - : Text that provides information that may help you resolve the problem, potentially including specific changes you might make to the CSP configuration.

## What went wrong?

This warning message means that due to the existence of a particular CSP directive, a resource wasn't loaded.

## See also

- [CSP errors and warnings](Web-HTTP-Guides-CSP-Errors--81dcd68020.md)
- [Content Security Policy](Web-HTTP-Guides-CSP--5295cefa75.md)
- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)
