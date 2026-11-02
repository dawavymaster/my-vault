---
title: 'MDN — Content-Security-Policy: form-action directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfbe79664aeea4a75ecc75346a11f350d8e88a1ea2ac9f7d06b89fc0b293b186
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — Content-Security-Policy: form-action directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/form-action/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/form-action/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.form-action`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`form-action`** directive restricts the URLs which can be used as the target of form submissions from a given context.

> [!WARNING]
> Whether `form-action` should block redirects after a form submission is [debated](https://github.com/w3c/webappsec-csp/issues/8) and browser implementations of this aspect are inconsistent (e.g., Firefox 57 doesn't block the redirects whereas Chrome 63 does).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>2</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Navigation directive](https://developer.mozilla.org/en-US/docs/Glossary/Navigation%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action) fallback</th>
      <td>No. Not setting this allows anything.</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: form-action 'none';
Content-Security-Policy: form-action <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No form submissions may be made. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Form submissions may be made to URLs that match any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`<host-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`<scheme-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'self'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

## Examples

### Meta tag configuration

```html
<meta http-equiv="Content-Security-Policy" content="form-action 'none'" />
```

### Apache configuration

```apacheconf
<IfModule mod_headers.c>
  Header set Content-Security-Policy "form-action 'none';"
</IfModule>
```

### Nginx configuration

```nginx
add_header Content-Security-Policy "form-action 'none';"
```

### Violation case

Using a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element with an action set to inline JavaScript will result in a CSP violation.

```html example-bad
<meta http-equiv="Content-Security-Policy" content="form-action 'none'" />

<form action="javascript:alert('Foo')" id="form1" method="post">
  <input type="text" name="fieldName" value="fieldValue" />
  <input type="submit" id="submit" value="submit" />
</form>

<!--
// Error: Refused to send form data because it violates the following
// Content Security Policy directive: "form-action 'none'".
-->
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/form-action)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
