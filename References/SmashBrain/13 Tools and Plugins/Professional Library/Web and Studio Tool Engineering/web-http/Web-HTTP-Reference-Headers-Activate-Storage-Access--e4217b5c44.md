---
title: MDN — Activate-Storage-Access header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Activate-Storage-Access
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ced777cca94cf3ddb85d8ea54e8dbc7a039f87e4f1592ce3c0cdb6da66e52196
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1380
---

# MDN — Activate-Storage-Access header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: requestStorageAccess() method](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) · [Request: credentials property](../web-api/Web-API-Request-credentials--6a56f4f003.md) · [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Sec-Fetch-Storage-Access header](Web-HTTP-Reference-Headers-Sec-Fetch-Storage-Access--b9b69b645c.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Activate-Storage-Access) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/activate-storage-access/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/activate-storage-access/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Activate-Storage-Access`

## Reference text

The HTTP **`Activate-Storage-Access`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) allows a server to activate a granted permission to access its [unpartitioned cookies](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in a cross-site request.

The server relies on permission state information provided in the request's [Sec-Fetch-Storage-Access](Web-HTTP-Reference-Headers-Sec-Fetch-Storage-Access--b9b69b645c.md) header.

The headers are collectively referred to as [storage access headers](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md).
They provide an efficient alternative to first loading the resource without cookies, using the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) to activate the permission, and then reloading the resource with cookies.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Activate-Storage-Access: retry; allowed-origin="https://foo.bar"
Activate-Storage-Access: retry; allowed-origin=*
Activate-Storage-Access: load
```

## Directives

- `retry`
  - : The server uses this token to indicate that it needs its third-party cookies in order to properly respond to this request.

    The server should check for `Sec-Fetch-Storage-Access: inactive` in the request before responding with this token to check that the permission has already been granted (but is inactive).
    The `allowed-origin` parameter must be specified to allow the specific origin (specify `*` to allow any origin).

    The browser should respond by activating an _already-granted_ storage-access permission, and retrying the request with unpartitioned cookies included.

- `load`
  - : The server uses this token to indicate that it is sending the browser an HTML document that needs to activate a pre-existing `storage-access` permission grant — in order to access unpartitioned cookies while it loads.

    The server should check for `Sec-Fetch-Storage-Access: inactive` or `Sec-Fetch-Storage-Access: active` in the request before responding with `load` to confirm that the permission has already been granted.

    The browser should respond by loading the resource and granting it access to its unpartitioned cookies.

## Description

The [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) provides a JavaScript mechanism to allow an embedded resource to request `storage-access` permission.
This enables sending third-party cookies in requests, which would otherwise be blocked by default in most browsers.
The resource must first be requested without cookies, so the server returns an uncredentialed version of the resource that will not have access to its own cookies.
After loading, this resource can call [Document.requestStorageAccess()](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) with transient activation to request the storage-access permission.
If granted by the user, the permission is stored by the browser in a key associated with the embedder and embedded _site_.
The browser must then reload the resource, which it can now request with cookies because it has the `active` permission state for the current context.

The permission is granted for a particular embedder/embedded site, but only _activated_ for a particular origin, and for a particular context such as an `<iframe>` or browser tab.
This means that if you load the same page in a new tab or `<iframe>`, the permission state of that context will be granted but `inactive`; it won't become `active` until the permission is activated.
Similarly, if you load another origin in the same site, the permission will be granted but you'll need to activate the permission for third-party cookies to be sent or loaded for that resource.

The resource has to be loaded at least once to be granted the storage-access permission.
However, once granted, a server can use `Activate-Storage-Access` to activate the permission for other origins and contexts.

The way this works is that:

1. The browser adds `Sec-Fetch-Storage-Access: inactive` to requests when the context has permission but it isn't active (along with the `Origin` header indicating the source of the request).
2. If the server gets `Sec-Fetch-Storage-Access: inactive` it can respond with `Activate-Storage-Access: retry; allowed-origin="<request_origin>"` to ask the browser to activate the permission for the context and retry the request.
3. If the browser gets the retry request, it activates the permission and sends the request again, this time with `Sec-Fetch-Storage-Access: active` and including cookies.
4. If the server sees a request with `Sec-Fetch-Storage-Access: active` and cookies, it responds with the credentialed version of the resource.
   Once loaded by the browser, this resource has access to its cookies as though it were a first-party resource.

Responses must also include the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header with `Sec-Fetch-Storage-Access`.

> [!NOTE]
> It is also possible (but less efficient) to activate a permission by loading a resource and calling `Document.requestStorageAccess()`.

## Examples

These examples show requests with [Sec-Fetch-Storage-Access](Web-HTTP-Reference-Headers-Sec-Fetch-Storage-Access--b9b69b645c.md) for contexts that have different storage access permission states, and corresponding responses with `Activate-Storage-Access`.
They use the example of a site, `https://mysite.example`, which includes an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) that embeds a user profile page, `embedded.com/user/profile`.

### Server activating a permission

This example assumes that the user has already granted permission for the context, but it has not yet been activated.
(With the API, we'd activate the permission by reloading the resource so it can call `Document.requestStorageAccess()`.)

The request is for a cross-site `<iframe>` with credentials mode ["include"](../web-api/Web-API-Request-credentials--6a56f4f003.md).
The browser has added `Sec-Fetch-Storage-Access: inactive` to the request, because the `secure-access` permission has been granted but not activated.
It hasn't added cookies because they are blocked by default.
The `Origin` is also set because the server needs to know the source of the request.

```http
GET /user/profile HTTP/1.1
Host: embedded.com
Origin: https://mysite.example
Sec-Fetch-Dest: iframe
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: navigate
Sec-Fetch-Storage-Access: inactive
Credentials-Mode: include
```

The server responds with `Activate-Storage-Access: retry; allowed-origin="https://mysite.example"`, indicating that the browser should activate the granted permission and retry the request with cookies.
The server includes the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header, as the response may change with `Sec-Fetch-Storage-Access`.

```http
HTTP/1.1 401 Unauthorized
Content-Type: text/html
Vary: Sec-Fetch-Storage-Access
Activate-Storage-Access: retry; allowed-origin="https://mysite.example"
```

The browser activates the permission and makes a new request.
Below you can see that it sets `Sec-Fetch-Storage-Access: active` and this time includes the third-party cookies.

```http
GET /user/profile HTTP/1.1
Host: embedded.com
Origin: https://mysite.example
Sec-Fetch-Dest: iframe
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: navigate
Sec-Fetch-Storage-Access: active
Credentials-Mode: include
Cookie: sessionid=abc123
```

The server then responds with the credentialed resource that includes `Activate-Storage-Access: load`.
The resource is loaded and has access to its cookies as though it were a first-party embed.

```http
HTTP/1.1 200 OK
Content-Type: text/html
Activate-Storage-Access: load
Vary: Sec-Fetch-Storage-Access

<html>
  ...
</html>
```

### secure-access permission initially not granted

This example assumes that it is the _first_ time that the user has visited a page that embeds anything from `embedded.com`, so the storage access permission has not been granted.

The headers can only activate a permission for a context that has already been granted — they can't be used to _grant_ the storage-access permission in the first place.
The embedded page must therefore be loaded without cookies and then call [Document.requestStorageAccess()](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) with transient activation to request the storage-access permission.
This is the same flow as if the headers were not present.

> [!NOTE]
> The headers are added where appropriate when the permission hasn't been granted, but don't materially affect the message flow or browser behavior.
> Since the example doesn't demonstrate the main purpose of the headers we have presented it after the "already granted" example.

The request is the same as in the previous example except that the browser has added `Sec-Fetch-Storage-Access: none`, because the `secure-access` permission has not been granted.
Again, cookies aren't added because they are blocked by default.

```http
GET /user/profile HTTP/1.1
Host: embedded.com
Origin: https://mysite.example
Sec-Fetch-Dest: iframe
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: navigate
Sec-Fetch-Storage-Access: none
Credentials-Mode: include
```

The server returns a non-credentialed version of the resource.
This includes the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header, as the response may change with `Sec-Fetch-Storage-Access`.
Note that it does not include `Activate-Storage-Access` as the server can't activate a permission if none has been granted.

```http
HTTP/1.1 200 OK
Content-Type: text/html
Vary: Sec-Fetch-Storage-Access

<html>
  ...
</html>
```

The embedded page would then call [Document.requestStorageAccess()](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) with transient activation to request the storage-access permission.
If the storage-access permission is granted for the embedded page, it is also activated.

It would then reload itself, resulting in the following request.
This time the browser adds `Sec-Fetch-Storage-Access: active` and includes the third-party cookies, reflecting the permission state of the embedded content.

```http
GET /user/profile HTTP/1.1
Host: embedded.com
Origin: https://mysite.example
Sec-Fetch-Dest: iframe
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: navigate
Sec-Fetch-Storage-Access: active
Credentials-Mode: include
Cookie: sessionid=abc123
```

The server responds with the credentialed version of the resource, which may be different to the first version that was loaded, and adds the header `Activate-Storage-Access: load`.
The browser loads the page, which will now have access to its own cookie information.

```http
HTTP/1.1 200 OK
Content-Type: text/html
Vary: Sec-Fetch-Storage-Access
Activate-Storage-Access: load

<html>
  ...
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Activate-Storage-Access)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Activate-Storage-Access)

## See also

- [Sec-Fetch-Storage-Access](Web-HTTP-Reference-Headers-Sec-Fetch-Storage-Access--b9b69b645c.md)
- [Storage access headers](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in _Storage Access API_
- [Storage access header sequences](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in _Storage Access API_
