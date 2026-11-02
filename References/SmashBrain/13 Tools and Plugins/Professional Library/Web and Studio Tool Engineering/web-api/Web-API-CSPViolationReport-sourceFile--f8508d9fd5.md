---
title: 'MDN — CSPViolationReport: sourceFile property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sourceFile
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d5dfe8a4a65b4b822330f813ae6f3aa48792a0c6c2acfb4bb6c8f672d9a4580
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 465
---

# MDN — CSPViolationReport: sourceFile property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How do you set up a local testing server?](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) · [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) · [CSPViolationReport: columnNumber property](Web-API-CSPViolationReport-columnNumber--a62cc9185f.md) · [CSPViolationReport: lineNumber property](Web-API-CSPViolationReport-lineNumber--a51fcd88b1.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sourceFile) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/sourcefile/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cspviolationreport/sourcefile/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ReportingObserver.ReportingObserver.options_parameter.types_property.csp-violation`

## Reference text

The **`sourceFile`** property of the [CSPViolationReport](Web-API-CSPViolationReport--bd0d585391.md) dictionary indicates the URL of the source file that violated the [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).

For a violation triggered by the use of an inline script, `sourceFile` is the URL of the current document.
Similarly, if a document successfully loads a script that then violates the document CSP, the `sourceFile` is the URL of the script.

This property is used with the [CSPViolationReport.lineNumber](Web-API-CSPViolationReport-lineNumber--a51fcd88b1.md) and [CSPViolationReport.columnNumber](Web-API-CSPViolationReport-columnNumber--a62cc9185f.md) properties, which together provide the exact location in the source that caused the violation.

Note however that if a document with a CSP that blocks external resources attempts to load an external resource, `sourceFile` will be `null`.
This is because the browser extracts the value from _the global object_ of the file that triggered the violation.
Because of the CSP restriction the external resource is never loaded, and therefore has no corresponding global object.

## Value

A string containing the URL of the file that triggered the violation, or `null`.

## Examples

### CSP inline script violation

This example triggers a CSP violation using an inline script, and reports the violation using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).

#### HTML

The HTML file below uses the [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element to set the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) `default-src` to `self`, which allows scripts and other resources to be loaded from the same origin, but does not allow inline scripts to be executed.
The document also includes an inline script, which should therefore trigger a CSP violation.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta
      http-equiv="Content-Security-Policy"
      content="default-src 'self'; report-to csp-endpoint" />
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
Each time the callback function is invoked, we get the body of the first entry of the reports array, and use it to log the file, line, and column of the violation to the console.

```js
// main.js
const observer = new ReportingObserver(
  (reports, observer) => {
    const cspViolationBody = reports[0].body;
    console.log(`sourceFile: ${cspViolationBody.sourceFile}`);
    console.log(`lineNumber: ${cspViolationBody.lineNumber}`);
    console.log(`columnNumber: ${cspViolationBody.columnNumber}`);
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

You can try this out using a [local server](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md).
Copy the above code into `test/index.html` and `test/main.js` and run the server in the root directory.
Assuming the address of the local server is `http://127.0.0.1:9999`, you can then load the HTML file from `http://127.0.0.1:9999/test/` (or `http://127.0.0.1:9999/test/index.html`).

With the above setup, the output of the log on Chrome is:

```plain
sourceFile: http://127.0.0.1:9999/test/
lineNumber: 15
columnNumber: 0
```

The result is similar for Firefox:

```plain
sourceFile: http://127.0.0.1:9999/test/
lineNumber: 15
columnNumber: 13
```

Note that the column number is different for the two browsers.
Chrome always appears to report `0`.
The value on Firefox represents the position of the first character after the end of the opening `<script>` element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sourceFile)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSPViolationReport/sourceFile)

## See also

- [SecurityPolicyViolationEvent.sourceFile](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sourceFile)
