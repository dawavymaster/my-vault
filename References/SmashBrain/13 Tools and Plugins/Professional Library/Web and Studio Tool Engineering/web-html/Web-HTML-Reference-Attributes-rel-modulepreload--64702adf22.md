---
title: MDN — `rel="modulepreload"` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/modulepreload
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d23680b79e2acd8550d955642efb098bdc21e008bb5bc0158f0c06bbcb6ca4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 706
---

# MDN — `rel="modulepreload"` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: credentials property](../web-api/Web-API-Request-credentials--6a56f4f003.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [`crossorigin` HTML attribute](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`rel` HTML attribute](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`rel="preload"` HTML attribute value](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [`<link>` HTML external resource link element](Web-HTML-Reference-Elements-link--3d96bb0983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/modulepreload) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/modulepreload/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/modulepreload/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.link.rel.modulepreload`

## Reference text

The **`modulepreload`** keyword, for the [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute of the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element, provides a declarative way to preemptively fetch a [module script](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), parse and compile it, and store it in the document's module map for later execution.

Preloading allows modules and their dependencies to be downloaded early, and can also significantly reduce the overall download and processing time.
This is because it allows pages to fetch modules in parallel, instead of sequentially as each module is processed and its dependencies are discovered.
Note however that you can't just preload everything!
What you choose to preload must be balanced against other operations that might then be starved, adversely affecting user experience.

Links with `rel="modulepreload"` are similar to those with [`rel="preload"`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md).
The main difference is that `preload` just downloads the file and stores it in the cache, while `modulepreload` gets the module, parses and compiles it, and puts the results into the module map so that it is ready to execute.

When using `modulepreload` the fetch request mode is always [`cors`](../web-api/Web-API-Request-mode--ccf8750b05.md), and the [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) property is used to determine the request [credential mode](../web-api/Web-API-Request-credentials--6a56f4f003.md).
If `crossorigin` is set to [`anonymous`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) or [`""`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) (default), then the credentials mode is [`same-origin`](../web-api/Web-API-Request-credentials--6a56f4f003.md), and user credentials such as cookies and authentication are only sent for requests with the `same-origin`.
If `crossorigin` is set to [`use-credentials`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) then the credentials mode is [`include`](../web-api/Web-API-Request-credentials--6a56f4f003.md), and user credentials for both single- and cross-origin requests.

The [`as`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute is optional for links with `rel="modulepreload"`, and defaults to `"script"`.
It can be set to `"script"`, `"style"`, `"json"`, `"text"`, or any script-like destination, such as `"audioworklet"`, `"paintworklet"`, `"serviceworker"`, `"sharedworker"`, or `"worker"`. The full set of allowed values is defined in the HTML spec's [module preload destination](https://html.spec.whatwg.org/multipage/links.html#module-preload-destination) mapping. For the list of script-like destinations, refer to the [Fetch spec](https://fetch.spec.whatwg.org/#request-destination-script-like).
An [`Event`](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event) named "error" is fired on the element if any other destination is used.

A browser _may_ additionally also choose to automatically fetch any dependencies of the module resource.
Note however that this is a browser-specific optimization — the only approach to ensure that all browsers will try to preload a module's dependencies is to individually specify them!
Further, the events named `load` or `error` fire immediately following success or failure of loading the _specified_ resources.
If dependencies are automatically fetched, no additional events are fired in the main thread (although you might monitor additional requests in a service worker or on the server).

## Examples

Consider the [basic-modules](https://github.com/mdn/js-examples/tree/main/module-examples/basic-modules) example ([live version](https://mdn.github.io/js-examples/module-examples/basic-modules/)), introduced in the [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) guide.

This has a file structure as shown below, consisting of the top level module `main.js`, which statically imports two dependency modules `modules/canvas.js` and `modules/square.js` using the [`import` statement](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md).

```plain
index.html
main.js
modules/
    canvas.js
    square.js
```

The HTML for the example below shows how `main.js` is fetched in a `<script>` element.
Only after `main.js` has loaded does the browser discover and fetch the two dependency modules.

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <title>Basic JavaScript module example</title>
    <script type="module" src="main.js"></script>
  </head>
  <body></body>
</html>
```

The HTML below updates the example to use `<link>` elements with `rel="modulepreload"` for the main file and each of the dependency modules.
This is much faster because the three modules all start downloading asynchronously and in parallel before they are needed.
By the time `main.js` has been parsed and its dependencies are known, they have already been fetched and downloaded.

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <title>Basic JavaScript module example</title>
    <link rel="modulepreload" href="main.js" />
    <link rel="modulepreload" href="modules/canvas.js" />
    <link rel="modulepreload" href="modules/square.js" />
    <script type="module" src="main.js"></script>
  </head>
  <body></body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/modulepreload)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/modulepreload)

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md) for a comparison of `<link rel="modulepreload">` and other similar performance improvement features.
- [Preloading modules](https://web.dev/articles/modulepreload) on web.dev
