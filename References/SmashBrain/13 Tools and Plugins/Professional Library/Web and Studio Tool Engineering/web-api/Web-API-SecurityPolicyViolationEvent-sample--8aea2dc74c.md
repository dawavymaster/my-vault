---
title: 'MDN — SecurityPolicyViolationEvent: sample property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sample
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d4b3aee76e8d4dc1540bb6d95b13e0047080e3bbe2477e3a71d6ba9f7f5126a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — SecurityPolicyViolationEvent: sample property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport: sample property](Web-API-CSPViolationReport-sample--00dcd50e53.md) · [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy (CSP) header](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) · [Content-Security-Policy: style-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-style-src--c54e0c85ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sample) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/sample/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/sample/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SecurityPolicyViolationEvent.sample`

## Reference text

*[worker availability: see upstream page]*

The **`sample`** read-only property of the [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md) interface is a string representing a sample of the resource that caused the [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) violation.

This is only for [`script-src*`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) and [`style-src*`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-style-src--c54e0c85ae.md) violations, when the corresponding `Content-Security-Policy` directive contains the [`'report-sample'`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) keyword.
In addition, this will only be populated if the resource is an inline script, event handler, or style — external resources causing a violation will not generate a sample.

> [!NOTE]
> Violation reports should be considered attacker-controlled data.
> The content of this field should be sanitized before storing or rendering.

## Value

A string containing a sample of the resource that caused the violation, usually the first 40 characters, or the empty string.

## Examples

```js
document.addEventListener("securitypolicyviolation", (e) => {
  console.log(e.sample);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sample)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sample)

## See also

- [CSPViolationReport.sample](Web-API-CSPViolationReport-sample--00dcd50e53.md)
