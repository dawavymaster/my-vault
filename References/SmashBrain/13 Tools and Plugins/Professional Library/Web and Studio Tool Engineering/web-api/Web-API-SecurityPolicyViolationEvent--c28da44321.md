---
title: MDN — SecurityPolicyViolationEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 549cf53ecc8faff7fedf659a3b1456cce0689ca25ab613295ed5e810ff93f605
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — SecurityPolicyViolationEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: securitypolicyviolation event](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: securitypolicyviolation event](Web-API-Element-securitypolicyviolation_event--03997ae713.md) · [Event](Web-API-Event--dafe6b375e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SecurityPolicyViolationEvent`

## Reference text

*[worker availability: see upstream page]*

The **`SecurityPolicyViolationEvent`** interface inherits from [Event](Web-API-Event--dafe6b375e.md), and represents the event object of a `securitypolicyviolation` event sent on an [Element](Web-API-Element-securitypolicyviolation_event--03997ae713.md), [Document](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md), or [worker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/securitypolicyviolation_event) when its [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is violated.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent)

## Constructor

- [SecurityPolicyViolationEvent()](Web-API-SecurityPolicyViolationEvent-SecurityPolicyViolationEvent--7e0190779c.md)
  - : Creates a new `SecurityPolicyViolationEvent` object instance.

## Instance properties

- [SecurityPolicyViolationEvent.blockedURI](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/blockedURI) *[read-only]*
  - : A string representing the URI of the resource that was blocked because it violates a policy.
- [SecurityPolicyViolationEvent.columnNumber](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/columnNumber) *[read-only]*
  - : The column number in the document or worker at which the violation occurred.
- [SecurityPolicyViolationEvent.disposition](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/disposition) *[read-only]*
  - : A string indicating whether the user agent is configured to enforce or just report the policy violation.
- [SecurityPolicyViolationEvent.documentURI](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/documentURI) *[read-only]*
  - : A string representing the URI of the document or worker in which the violation occurred.
- [SecurityPolicyViolationEvent.effectiveDirective](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/effectiveDirective) *[read-only]*
  - : A string representing the directive that was violated.
- [SecurityPolicyViolationEvent.lineNumber](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/lineNumber) *[read-only]*
  - : The line number in the document or worker at which the violation occurred.
- [SecurityPolicyViolationEvent.originalPolicy](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/originalPolicy) *[read-only]*
  - : A string containing the policy whose enforcement caused the violation.
- [SecurityPolicyViolationEvent.referrer](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/referrer) *[read-only]*
  - : A string representing the URL for the referrer of the resources whose policy was violated, or `null`.
- [SecurityPolicyViolationEvent.sample](Web-API-SecurityPolicyViolationEvent-sample--8aea2dc74c.md) *[read-only]*
  - : A string representing a sample of the resource that caused the violation, usually the first 40 characters. This will only be populated if the resource is an inline script, event handler, or style — external resources causing a violation will not generate a sample.
- [SecurityPolicyViolationEvent.sourceFile](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sourceFile) *[read-only]*
  - : If the violation occurred as a result of a script, this will be the URL of the script; otherwise, it will be `null`.
    Both `columnNumber` and `lineNumber` should have non-null values if this property is not `null`.
- [SecurityPolicyViolationEvent.statusCode](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/statusCode) *[read-only]*
  - : A number representing the HTTP status code of the document or worker in which the violation occurred.
- [SecurityPolicyViolationEvent.violatedDirective](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/violatedDirective) *[read-only]*
  - : A string representing the directive that was violated.
    This is a historical alias of [`effectiveDirective`](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/effectiveDirective).

## Examples

```js
document.addEventListener("securitypolicyviolation", (e) => {
  console.log(e.blockedURI);
  console.log(e.violatedDirective);
  console.log(e.originalPolicy);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent)

## See also

- HTTP [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
- [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md)
- The [securitypolicyviolation](Web-API-Element-securitypolicyviolation_event--03997ae713.md) event of the [Element](Web-API-Element--269bf6482f.md) interface
- The [securitypolicyviolation](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md) event of the [Document](Web-API-Document--50ea3a2869.md) interface
- The [securitypolicyviolation](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/securitypolicyviolation_event) event of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface
