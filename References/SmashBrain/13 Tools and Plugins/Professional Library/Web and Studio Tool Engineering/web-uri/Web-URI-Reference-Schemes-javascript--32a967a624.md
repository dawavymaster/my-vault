---
title: 'MDN — javascript: URLs'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb5ce4d0182237fa987224e8f1901bc0809560a2bfdc0345b4ed863a9dfbe661
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 712
---

# MDN — javascript: URLs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML DOM API](../web-api/Web-API-HTML_DOM_API--7b98315e5a.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: location property](../web-api/Web-API-Window-location--ecdb89d87d.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/javascript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/javascript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-scheme`
- spec-urls: `https://html.spec.whatwg.org/multipage/browsing-the-web.html#the-javascript:-url-special-case`

## Reference text

> [!WARNING]
> Using `javascript:` URLs on the web is discouraged as it may lead to execution of arbitrary code, similar to the ramifications of using [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md). It may also reduce [accessibility](https://developer.mozilla.org/en-US/docs/Glossary/accessibility) because it deviates from normal link behavior.

**JavaScript URLs**, URLs prefixed with the `javascript:` scheme, are used as fake navigation targets that execute JavaScript when the browser attempts to navigate. If the URL evaluates to a string, it is treated as HTML and rendered by the browser.

## Syntax

```url
javascript:<script>
```

- `javascript:`
  - : The scheme of the URL.
- `<script>`
  - : The JavaScript code to execute. The code will be parsed as a script.

## Description

`javascript:` URLs can be used anywhere a URL is a navigation target. This includes, but is not limited to:

- The [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute of an `<a>` or `<area>` element.
- The [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of a `<form>` element.
- The [`src`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute of an `<iframe>` element.
- The [`window.location`](../web-api/Web-API-Window-location--ecdb89d87d.md) JavaScript property.
- The browser address bar itself.

> [!NOTE]
> Some other contexts that use URLs, such as the [`href`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute of `<link>` elements, do not allow `javascript:` URLs, because they are resource locations, not navigation targets. For these cases, if you want to write JavaScript inline, use [`data:`](Web-URI-Reference-Schemes-data--70936cbe8a.md) URLs with the `text/javascript` MIME type.

When a browser attempts to navigate to such a location, it parses and executes the script body. The script may have a _completion value_ (not a return value), which is the same value if the script were executed with [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md). If the last statement is an [expression](../web-javascript/Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md), the completion value is the value of that expression. If this completion value is a string, that string is treated as an HTML document and the browser navigates to a new document with that content, using the same URL as the current page. No history entry is created. If the completion value is not a string, the browser only executes the code and does not navigate. Therefore, it's often recommended that if the script ends with a function call like `javascript:foo()`, you should prefix it with [void](../web-javascript/Web-JavaScript-Reference-Operators-void--ce5ef28def.md) to prevent accidental navigation if the function happens to return a string.

`javascript:` navigation may be blocked by [content security policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) settings, in particular [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript).

## Examples

### Using `javascript:` URLs as href targets

In this example, the `href` attribute of an `<a>` element is set to a `javascript:` URL that alerts a message when clicked:

```html example-bad
<a href="javascript:alert('Hello, world!')">Click me</a>
```

Because [alert()](../web-api/Web-API-Window-alert--b0356be752.md) returns `undefined`, the browser does not navigate to a new page. This is a bad practice because the link is actually not a hyperlink. Consider making it a button instead:

```html example-good
<button id="btn">Click me</button>
<script>
  document.getElementById("btn").addEventListener("click", () => {
    alert("Hello, world!");
  });
</script>
```

In this example, the `href` attribute of an `<a>` element is set to a `javascript:` URL that navigates to a new page with the content "Hello, world!":

```html example-bad
<a href="javascript:pageContent">Click me</a>
<script>
  // Use a var so it becomes a global variable and can be read elsewhere
  var pageContent = "Hello, world!";
</script>
```

Note that because `javascript:` URLs do not create history entries, there's no way to go back to the previous page without refreshing.

### Using `javascript:` URLs as form actions

In this example, the `action` attribute of a `<form>` element is set to a `javascript:` URL that alerts a message when submitted:

```html example-bad
<form action="javascript:alert(myInput.value)">
  <input id="myInput" />
  <input type="submit" value="Submit" />
</form>
```

Instead of doing this, consider listening for the form's `submit` event and handling it with JavaScript:

```html example-good
<form id="myForm">
  <input id="myInput" />
  <input type="submit" value="Submit" />
</form>
<script>
  document.getElementById("myForm").addEventListener("submit", (event) => {
    event.preventDefault();
    alert(document.getElementById("myInput").value);
  });
</script>
```

### Using `javascript:` URLs as iframe sources

In this example, the `src` attribute of an `<iframe>` element is set to a `javascript:` URL that navigates to a new page with the content "Hello, world!":

```html example-bad
<iframe src="javascript:pageContent"></iframe>
<script>
  // Use a var so it becomes a global variable and can be read elsewhere
  var pageContent = "Hello, world!";
</script>
```

Instead of doing this, consider setting the `srcdoc` attribute instead:

```html example-good
<iframe id="myFrame"></iframe>
<script>
  document.getElementById("myFrame").srcdoc = "Hello, world!";
</script>
```

### Using `javascript:` URLs with window.location

In this example, the `window.location` property is set to a `javascript:` URL that navigates to a new page with the content "Hello, world!":

```js example-bad
window.location = "javascript:'Hello world!'";
```

Instead of doing this, consider using [DOM APIs](../web-api/Web-API-HTML_DOM_API--7b98315e5a.md) to modify the page content. For example:

```js example-good
document.body.textContent = "Hello, world!";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/javascript)

## See also

- [URIs](Web-URI--bf798014c0.md)
- [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
- [IANA list of URI schemes](https://www.iana.org/assignments/uri-schemes)
