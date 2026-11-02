---
title: 'MDN — CSPViolationReport: referrer property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/referrer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd6892efccb711fc74b3410266e5b2318864916916c16650508c5df843b1e5d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
---

# MDN — CSPViolationReport: referrer property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy (CSP) header](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/referrer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/referrer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/referrer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.csp-violation`

## Reference text

The **`referrer`** property of the [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) dictionary is a string that represents the URL of the referring page of the resource who's [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) was violated.

The referrer is the page that caused the page with the CSP violation to be loaded. For example, if we followed a link to a page with a CSP violation, the `referrer` is the page that we navigated from.

## Value

A string representing the URL for the referrer of the page with the CSP violation, or null.

Note that if the referrer is an HTTP(S) URL then any username, password or fragment is removed.
If the URL scheme is not `http:` or `https:` then just the scheme is returned.

## Examples

### CSP inline script violation showing referrer

This example triggers a CSP violation using an inline script, and reports the violation using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).
We navigate to the page from another page and log the `referrer`, `documentURL`, and `blockedURL`.

#### HTML

First we define our referrer page `/bounce/index.html`.
This page just contains a link to another page `../report_sample/index.html`.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width" />
  </head>
  <body>
    <ul>
      <li><a href="../report_sample/">report sample</a></li>
    </ul>
  </body>
</html>
```

The `../report_sample/index.html` HTML file is defined below.
This uses the [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element to set the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `script-src-elem` to `self`, which allows scripts to be loaded from the same domain, but does not allow inline scripts to be executed.
The document also includes an inline script, which will trigger a CSP violation.

```html
<!doctype html>
<!-- /report_sample/index.html -->
<html lang="en">
  <head>
    <meta
      http-equiv="Content-Security-Policy"
      content="script-src-elem 'self' 'report-sample'" />
    <script src="main.js"></script>
  </head>
  <body>
    <script>
      const int = 4;
    </script>
  </body>
</html>
```

#### JavaScript (main.js)

The report sample above also loads the external script `main.js`, which is shown below.
Because this is loaded from the same domain as the HTML, it is not blocked by the CSP.

The script creates a new [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) to observe content violation reports of type `"csp-violation"`.
Each time the callback function is invoked, we get the body of the first entry of the reports array, and use it to log the violation `documentURL`, `referrer`, and `blockedURL` to the console.

```js
// main.js
const observer = new ReportingObserver(
  (reports, observer) => {
    console.log(`documentURL: ${reports[0].body.referrer}`);
    console.log(`referrer: ${reports[0].body.referrer}`);
    console.log(`blockedURL: ${reports[0].body.blockedURL}`);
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

The console output for the above code would look a bit like that below (the site will depend on how the pages are served):

```plain
documentURL: http://127.0.0.1:9999/report_sample/
referrer: http://127.0.0.1:9999/bounce/
blockedURL: inline
```

Note that `referrer` is the page we navigated from, `documentURL` is the page with the CSP violation, and `blockedURL` is not a URL at all in this case, but an indication that the violation was caused by an unsafe inline script.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/referrer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/referrer)

## See also

- [SecurityPolicyViolationEvent.referrer](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/referrer)
- [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md)
