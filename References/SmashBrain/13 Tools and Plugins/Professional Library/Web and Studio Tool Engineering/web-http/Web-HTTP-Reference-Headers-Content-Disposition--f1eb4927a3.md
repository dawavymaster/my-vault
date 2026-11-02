---
title: MDN — Content-Disposition header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63d894537641d4067a56d9f83ec6f675c2365d6251add1611edd3868f3412f99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 887
---

# MDN — Content-Disposition header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [FormData](../web-api/Web-API-FormData--8065b9d797.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-disposition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-disposition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Disposition`

## Reference text

The HTTP **`Content-Disposition`** header indicates whether content should be displayed _inline_ in the browser as a web page or part of a web page or downloaded as an _attachment_ locally.

In a multipart body, the header must be used on each subpart to provide information about its corresponding field. The subpart is delimited by the _boundary_ defined in the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header. When used on the body itself, `Content-Disposition` has no effect.

The `Content-Disposition` header is defined in the larger context of MIME messages for email, but only a subset of the possible parameters apply to HTTP forms and [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests. Only the value `form-data`, as well as the optional directive `name` and `filename`, can be used in the HTTP context.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header) (for the main body),<br />[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
        [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header) (for a subpart of a multipart body)
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

### As a response header for the main body

The first parameter in the HTTP context is either `inline` (default value, indicating it can be displayed inside the Web page, or as the Web page) or `attachment` (indicating it should be downloaded; most browsers presenting a 'Save as' dialog, prefilled with the value of the `filename` parameters if present).

```http
Content-Disposition: inline
Content-Disposition: inline; filename="file name.jpg"
Content-Disposition: inline; filename*=UTF-8''file%20name.jpg
Content-Disposition: attachment
Content-Disposition: attachment; filename="file name.jpg"
Content-Disposition: attachment; filename*=UTF-8''file%20name.jpg
```

The quotes around the file name are optional, but are necessary if you use special characters in the file name, such as spaces.

A `filename` can also be provided with `Content-Disposition: inline`. Browsers may use it as the default name when the user saves the resource, for example with the "Save as" command.

The parameters `filename` and `filename*` differ only in that `filename*` uses the encoding defined in [RFC 5987](https://www.rfc-editor.org/rfc/rfc5987.html).
When both `filename` and `filename*` are present in a single header field value, `filename*` is preferred over `filename` when both are understood. It's recommended to include both for maximum compatibility, and you can convert `filename*` to `filename` by substituting non-ASCII characters with ASCII equivalents (such as converting `é` to `e`).
You may want to avoid percent escape sequences in `filename`, because they are handled inconsistently across browsers. (Firefox and Chrome decode them, while Safari does not.)

Browsers may apply transformations to conform to the file system requirements, such as converting path separators (`/` and `\`) to underscores (`_`).

> [!NOTE]
> The HTML `<a>` element's [`download`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute, when honored, overrides the `Content-Disposition: inline` behavior, but the `filename` parameter of `Content-Disposition` overrides the name in the `download` attribute.

### As a header for a multipart body

A `multipart/form-data` body requires a `Content-Disposition` header to provide information about each subpart of the form (e.g., for every form field and any files that are part of field data).
The first directive is always `form-data`, and the header must also include a `name` parameter to identify the relevant field. Additional directives are case-insensitive.
The value of any arguments (after the `=` sign) may be either a token or a quoted string.
Quoted strings are recommended, and many server implementations require the values to be quoted.
This is because a token must be US-ASCII for MIME type headers like `Content-Disposition`, and US-ASCII does not allow some characters that are common in filenames and other values.
Multiple parameters are separated by a semicolon (`;`).

```http
Content-Disposition: form-data; name="fieldName"
Content-Disposition: form-data; name="fieldName"; filename="filename.jpg"
```

#### Directives

- `name`
  - : Is followed by a string containing the name of the HTML field in the form that the content of this subpart refers to. When dealing with multiple files in the same field (for example, the [`multiple`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute of an `{{HTMLElement("input","&lt;input type=\"file\"&gt;")}}` element), there can be several subparts with the same name.

    A `name` with a value of `'_charset_'` indicates that the part is not an HTML field, but the default charset to use for parts without explicit charset information.

- `filename`
  - : Is followed by a string containing the original name of the file transmitted. This parameter provides mostly indicative information. The suggestions in [RFC2183](https://www.rfc-editor.org/info/rfc2183/#section-2.3) apply:
    - Prefer ASCII characters if possible (the client may percent-encode it, as long as the server implementation decodes it).
    - Any path information should be stripped, such as by replacing `/` with `_`.
    - When writing to disk, it should not overwrite an existing file.
    - Avoid creating special files with security implications, such as creating a file on the command search path.
    - Satisfy other file system requirements, such as restricted characters and length limits.

Note that the request header does not have the `filename*` parameter and does not allow RFC 5987 encoding.

## Examples

### Triggering download prompt for a resource

The following response triggers the "Save As" dialog in a browser:

```http
200 OK
Content-Type: text/html; charset=utf-8
Content-Disposition: attachment; filename="cool.html"
Content-Length: 21

<HTML>Save me!</HTML>
```

The HTML file will be downloaded rather than displayed in the browser.
Most browsers will prompt users to save it with the `cool.html` file name by default (as specified in the `filename` directive).

### HTML posting multipart/form-data content type

The following example shows an HTML form sent using `multipart/form-data` using the `Content-Disposition` header.
In practice, the boundary value `delimiter123` would be a browser-generated string like `----8721656041911415653955004498`:

```http
POST /test.html HTTP/1.1
Host: example.org
Content-Type: multipart/form-data;boundary="delimiter123"

--delimiter123
Content-Disposition: form-data; name="field1"

value1
--delimiter123
Content-Disposition: form-data; name="field2"; filename="example.txt"

value2
--delimiter123--
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition)

## See also

- [HTML Forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- The [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) defining the boundary of the multipart body.
- The [FormData](../web-api/Web-API-FormData--8065b9d797.md) interface used to prepare form data for use in the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) or [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) APIs.
