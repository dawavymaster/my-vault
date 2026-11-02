---
title: 'MDN — CSPViolationReport: originalPolicy property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/originalPolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 125982328fae595ad9f7258c45cd8770f766577fcc4ce58b026ec5f6563c56ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — CSPViolationReport: originalPolicy property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [CSPViolationReport: effectiveDirective property](Web-API-CSPViolationReport-effectiveDirective--4c7bb9469f.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/originalPolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/originalpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/originalpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.csp-violation`

## Reference text

The **`originalPolicy`** property of the [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) dictionary is a string that represents the [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) whose enforcement uncovered the violation.

This is the string in the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) HTTP response header that contains the list of [directives](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) and their values that make the CSP policy.
Note that this differs from the [effectiveDirective](Web-API-CSPViolationReport-effectiveDirective--4c7bb9469f.md), which is the specific directive that is effectively being violated (and which might not be explicitly listed in the policy if `default-src` is used).

## Value

A string representing the policy whose enforcement uncovered the violation.

## Examples

### CSP inline script violation

This example triggers a CSP violation using an inline script, and reports the violation using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).
In particular, it logs the `effectiveDirective` and the `originalPolicy`, making the difference clear.

#### HTML

The HTML file below uses the [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element to set the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `default-src` to `self`, which allows scripts and other resources to be loaded from the same domain, but does not allow inline scripts to be executed.
The document also includes an inline script, which should trigger a CSP violation.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta
      http-equiv="Content-Security-Policy"
      content="default-src 'self'; report-to csp-endpoint" />
    <!-- This is the (original) CSP policy -->
    <meta
      http-equiv="Reporting-Endpoints"
      content="csp-endpoint='https://example.com/csp-reports'" />
    <script src="main.js"></script>
    <title>CSP: Violation due to inline script</title>
  </head>
  <body>
    <h1>CSP: Violation due to inline script</h1>
    <script>
      const int = 4;
    </script>
  </body>
</html>
```

#### JavaScript (main.js)

The document above also loads the external script `main.js`, which is shown below.
Because this is loaded from the same domain as the HTML, it is not blocked by the CSP.

The script creates a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) to observe content violation reports of type `"csp-violation"`.
Each time the callback function is invoked, we get the body of the first entry of the reports array, and use it to log the effectiveDirective and `originalPolicy` of the violation to the console.

```js
// main.js
const observer = new ReportingObserver(
  (reports, observer) => {
    console.log(`effectiveDirective: ${reports[0].body.effectiveDirective}`);
    // effectiveDirective: script-src-elem
    console.log(`originalPolicy: ${reports[0].body.originalPolicy}`);
    // originalPolicy: default-src 'self'; report-to csp-endpoint
  },
  {
    types: ["csp-violation"],
    buffered: true,
  },
);

observer.observe();
```

Note that while there might be multiple reports in the returned array, for brevity we only log the values of the first element.

#### Results

The console output for the above code is:

```plain
effectiveDirective: script-src-elem
originalPolicy: default-src 'self'; report-to csp-endpoint
```

Note that the `originalPolicy` matches the `<meta>` content of the `Content-Security-Policy` directive in the HTML, and specifies that the policy is `self` by default (`default-src 'self'`).

The `effectiveDirective` is `script-src-elem`, which specifies valid sources for JavaScript [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.
This is the specific directive that has effectively been violated, even though `default-src` was set in the policy.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/originalPolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/originalPolicy)

## See also

- [SecurityPolicyViolationEvent.originalPolicy](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/originalPolicy)
