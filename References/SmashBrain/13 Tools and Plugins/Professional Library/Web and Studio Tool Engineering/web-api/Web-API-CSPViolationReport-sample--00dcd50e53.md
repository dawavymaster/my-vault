---
title: 'MDN — CSPViolationReport: sample property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sample
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d9832f59ad6d19bc64baf8e9c09c1240db5968e1e9903e4db2c50fd025d6518
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — CSPViolationReport: sample property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [SecurityPolicyViolationEvent: sample property](Web-API-SecurityPolicyViolationEvent-sample--8aea2dc74c.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy (CSP) header](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sample) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/sample/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/sample/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.csp-violation`

## Reference text

The **`sample`** property of the [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) dictionary is a string that contains a part of the resource that violated the [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).

This sample is usually the first 40 characters of the inline script, event handler, or style that violated a CSP restriction.
If not populated it is the empty string `""`.

Note that this is only populated when attempting to load _inline_ scripts, event handlers, or styles that violate CSP [`script-src*`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) and [`style-src*`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-style-src--c54e0c85ae.md) rules — external resources that violate the CSP will not generate a sample.
In addition, a sample is only included if the `Content-Security-Policy` directive that was violated also contains the [`'report-sample'`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) keyword.

> [!NOTE]
> Violation reports should be considered attacker-controlled data.
> The content of this field _in particular_ should be sanitized before storing or rendering.

## Value

A string containing a sample of the inline resource that violated the CSP, usually the first 40 characters, or the empty string.

## Examples

### CSP inline script violation

This example triggers a CSP violation using an inline script, and reports the violation using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).
We also add `'report-sample'` to the CSP in order to populate a `sample` in the body.

#### HTML

The HTML file below uses the [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element to set the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `script-src-elem` to `self`, which allows scripts to be loaded from the same domain, but does not allow inline scripts to be executed.
We include `'report-sample'` in the directive so that a sample is generated.
The document also includes an inline script, which should trigger a CSP violation.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta
      http-equiv="Content-Security-Policy"
      content="script-src-elem 'self' 'report-sample'" />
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
Each time the callback function is invoked, we get the body of the first entry of the reports array, and use it to log the violation `sample` to the console.

```js
// main.js
const observer = new ReportingObserver(
  (reports, observer) => {
    console.log(`sample: ${reports[0].body.sample}`);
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
sample: const int = 4;
```

In this case the sample contains the entire content of the inline script.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sample)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sample)

## See also

- [SecurityPolicyViolationEvent.sample](Web-API-SecurityPolicyViolationEvent-sample--8aea2dc74c.md)
