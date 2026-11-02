---
title: MDN — Redirections in HTTP
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2f209efd7436ae414f89551132598189abfc8f0b1174734cbf44ac928190d6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1851
---

# MDN — Redirections in HTTP

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [Window: location property](../web-api/Web-API-Window-location--ecdb89d87d.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/redirections/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/redirections/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**URL redirection**, also known as _URL forwarding_, is a technique to give more than one URL address to a page, a form, a whole website, or a web application. HTTP has a special kind of response, called a **_HTTP redirect_**, for this operation.

Redirects accomplish numerous goals:

- Temporary redirects during site maintenance or downtime
- Permanent redirects to preserve existing links/bookmarks after changing the site's URLs, progress pages when uploading a file, etc.

## Principle

In HTTP, redirection is triggered by a server sending a special _redirect_ response to a request. Redirect responses have [status codes](Web-HTTP-Reference-Status--c471266999.md) that start with `3`, and a [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header holding the URL to redirect to.

When browsers receive a redirect, they immediately load the new URL provided in the `Location` header. Besides the small performance hit of an additional round-trip, users rarely notice the redirection.

<!--
%%{init: { "sequence": { "wrap": true, "width":250, "noteAlign": "center", "messageAlign": "center" }} }%%

sequenceDiagram
    participant Client
    participant Server

    Note left of Client: Request resource
    Client->>Server: GET /doc HTTP/1.1
    Note right of Server: Resource moved<br>Respond with new location
    Server->>Client: HTTP/1.1 301 Moved Permanently<br/>Location: /doc_new

    Note left of Client: Request resource at new location
    Client->>Server: GET /doc_new HTTP/1.1
    Note right of Server: Return resource
    Server->>Client: HTTP/1.1 200 OK
-->

[Source image: A request made from client to server. The server responds with "301:moved permanently" and the new URL for the resource. The client makes a GET request for the new URL which is returned by the server, with a 200 OK response.](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections/httpredirect.svg)

There are several types of redirects, sorted into three categories:

1. [Permanent redirections](#permanent_redirections)
2. [Temporary redirections](#temporary_redirections)
3. [Special redirections](#special_redirections)

### Permanent redirections

These redirections are meant to last forever. They imply that the original URL should no longer be used, and replaced with the new one. Search engine robots, RSS readers, and other crawlers will update the original URL for the resource.

| Code  | Text                 | Method handling                                                                                         | Typical use case                                            |
| ----- | -------------------- | ------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `301` | `Moved Permanently`  | [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) methods unchanged. Others may or may not be changed to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md). [1] | Reorganization of a website.                                |
| `308` | `Permanent Redirect` | Method and body not changed.                                                                            | Reorganization of a website, with non-GET links/operations. |

\[1] The specification did not intend to allow method changes, but there are existing user agents that do change their method. [308](Web-HTTP-Reference-Status-308--7765e19823.md) was created to remove the ambiguity of the behavior when using non-`GET` methods.

### Temporary redirections

Sometimes the requested resource can't be accessed from its canonical location, but it can be accessed from another place. In this case, a temporary redirect can be used.

Search engine robots and other crawlers don't memorize the new, temporary URL. Temporary redirections are also used when creating, updating, or deleting resources, to show temporary progress pages.

| Code  | Text                 | Method handling                                                                                         | Typical use case                                                                                                                                 |
| ----- | -------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `302` | `Found`              | [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) methods unchanged. Others may or may not be changed to [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md). [2] | The Web page is temporarily unavailable for unforeseen reasons.                                                                                  |
| `303` | `See Other`          | [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) methods unchanged. Others _changed_ to `GET` (body lost).                         | Used to redirect after a [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) or a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), so that refreshing the result page doesn't re-trigger the operation. |
| `307` | `Temporary Redirect` | Method and body not changed                                                                             | The Web page is temporarily unavailable for unforeseen reasons. Better than `302` when non-`GET` operations are available on the site.           |

\[2] The specification did not intend to allow method changes, but there are existing user agents that do change their method. [307](Web-HTTP-Reference-Status-307--588e1964e8.md) was created to remove the ambiguity of the behavior when using non-`GET` methods.

### Special redirections

[304](Web-HTTP-Reference-Status-304--20b448d92b.md) (Not Modified) redirects a page to the locally cached copy (that was stale), and [300](Web-HTTP-Reference-Status-300--fe30794142.md) (Multiple Choices) is a manual redirection: the body, presented by the browser as a Web page, lists the possible redirections and the user clicks on one to select it.

| Code  | Text               | Typical use case                                                                                                                                                         |
| ----- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `300` | `Multiple Choices` | Not many: the choices are listed in an HTML page in the body. Machine-readable choices are encouraged to be sent as [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) headers with `rel=alternate`. |
| `304` | `Not Modified`     | Sent for revalidated conditional requests. Indicates that the cached response is still fresh and can be used.                                                            |

## Alternative way of specifying redirections

HTTP redirects aren't the only way to define redirections. There are two others:

1. HTML redirections with the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element
2. JavaScript redirections via the [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md)

### HTML redirections

HTTP redirects are the best way to create redirections, but sometimes you don't have control over the server. In that case, try a [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element with its [`http-equiv`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) attribute set to `Refresh` in the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) of the page. When displaying the page, the browser will go to the indicated URL.

```html
<head>
  <meta http-equiv="Refresh" content="0; URL=https://example.com/" />
</head>
```

The [`content`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) attribute should start with a number indicating how many seconds the browser should wait before redirecting to the given URL. Always set it to `0` for accessibility compliance.

Obviously, this method only works with HTML, and cannot be used for images or other types of content.

### JavaScript redirections

Redirections in JavaScript are performed by setting a URL string to the [window.location](../web-api/Web-API-Window-location--ecdb89d87d.md) property, loading the new page:

```js
window.location = "https://example.com/";
```

Like HTML redirections, this can't work on all resources, and obviously, this will only work on clients that execute JavaScript. On the other hand, there are more possibilities: for example, you can trigger the redirect only if some conditions are met.

### Order of precedence

With three ways to trigger redirections, several ways can be used at the same time. But which is applied first?

1. HTTP redirects always execute first — they exist when there is not even a transmitted page.
2. Somewhat surprisingly, JavaScript redirects execute next, before HTML redirects. This is because the `<meta>` redirect happens after the page is _completely loaded_, which is after all scripts have executed.
3. HTML redirects ([meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)) execute if there weren't any HTTP redirects or JavaScript redirects that were executed before the page was loaded.
4. If there is any JavaScript redirect that happens after the page is loaded (for example, on a button click), it will execute last if the page isn't already redirected by the previous methods.

When possible, use HTTP redirects and don't add [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element redirects. If someone changes the HTTP redirects but forgets to change the HTML redirects, the redirects will no longer be identical, which could cause an infinite loop or other nightmares.

## Use cases

There are numerous use cases for redirects, but as performance is impacted with every redirect, their use should be kept to a minimum.

### Domain aliasing

Ideally, there is one location, and therefore one URL, for each resource. But there are reasons for alternative names for a resource:

- Expanding the reach of your site
  - : A common case is when a site resides at `www.example.com`, but accessing it from `example.com` should also work. Redirections for `example.com` to `www.example.com` are thus set up. You might also redirect from common synonyms or frequent typos of your domains.
- Moving to a new domain
  - : For example, your company was renamed, but you want existing links or bookmarks to still find you under the new name.
- Forcing [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)
  - : Requests to the `http://` version of your site will redirect to the `https://` version of your site.

### Keeping links alive

When you restructure websites, URLs change. Even if you update your site's links to match the new URLs, you have no control over the URLs used by external resources.

You don't want to break these links, as they bring valuable users and help your SEO, so you set up redirects from the old URLs to the new ones.

> [!NOTE]
> This technique does work for internal links, but try to avoid having internal redirects. A redirect has a significant performance cost (as an extra HTTP request occurs). If you can avoid it by correcting internal links, you should fix those links instead.

### Temporary responses to unsafe requests

[Unsafe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) requests modify the state of the server and the user shouldn't resend them unintentionally.

Typically, you don't want your users to resend [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) or [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) requests. If you serve the response as the result of this request, a press of the reload button will resend the request (possibly after a confirmation message).

In this case, the server can send back a [303](Web-HTTP-Reference-Status-303--50871266bf.md) (See Other) response for a URL that will contain the right information. If the reload button is pressed, only that page is redisplayed, without replaying the unsafe requests.

### Temporary responses to long requests

Some requests may need more time on the server, like [DELETE](Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) requests that are scheduled for later processing. In this case, the response is a [303](Web-HTTP-Reference-Status-303--50871266bf.md) (See Other) redirect that links to a page indicating that the action has been scheduled, and eventually informs about its progress, or allows you to cancel it.

## Configuring redirects in common servers

### Apache

Redirects can be set either in the server config file or in the `.htaccess` of each directory.

The [`mod_alias`](https://httpd.apache.org/docs/current/mod/mod_alias.html) module has `Redirect` and `RedirectMatch` directives that set up [302](Web-HTTP-Reference-Status-302--561a33214d.md) redirects by default:

```apacheconf
<VirtualHost *:443>
  ServerName example.com
  Redirect / https://www.example.com
</VirtualHost>
```

The URL `https://example.com/` will be redirected to `https://www.example.com/`, as will any files or directories under it (`https://example.com/some-page` will be redirected to `https://www.example.com/some-page`)

`RedirectMatch` does the same, but takes a [regular expression](https://developer.mozilla.org/en-US/docs/Glossary/regular%20expression) to define a collection of affected URLs:

```apacheconf
RedirectMatch ^/images/(.*)$ https://images.example.com/$1
```

All documents in the `images/` directory will redirect to a different domain.

If you don't want a temporary redirect, an extra parameter (either the HTTP status code to use or the `permanent` keyword) can be used to set up a different redirect:

```apacheconf
Redirect permanent / https://www.example.com
# …acts the same as:
Redirect 301 / https://www.example.com
```

The [`mod_rewrite`](https://httpd.apache.org/docs/current/mod/mod_rewrite.html) module can also create redirects. It is more flexible, but a bit more complex.

### Nginx

In Nginx, you create a specific server block for the content you want to redirect:

```nginx
server {
  listen 80;
  server_name example.com;
  return 301 $scheme://www.example.com$request_uri;
}
```

To apply a redirect to a directory or only certain pages, use the `rewrite` directive:

```nginx
rewrite ^/images/(.*)$ https://images.example.com/$1 redirect;
rewrite ^/images/(.*)$ https://images.example.com/$1 permanent;
```

### IIS

In IIS, you use the [`<httpRedirect>`](https://learn.microsoft.com/en-us/iis/configuration/system.webServer/httpRedirect/) element to configure redirections.

## Redirection loops

Redirection loops happen when additional redirections follow the one that has already been followed. In other words, there is a loop that will never be finished and no page will ever be found.

Most of the time this is a server problem, and if the server can detect it, it will send back a [500](Web-HTTP-Reference-Status-500--442dc34299.md) `Internal Server Error`. If you encounter such an error soon after modifying a server configuration, this is likely a redirection loop.

Sometimes, the server won't detect it: a redirection loop can spread over several servers which each don't have the full picture. In this case, browsers will detect it and display an error message. Firefox displays:

> Firefox has detected that the server is redirecting the request for this address in a way that will never terminate.

…while Chrome displays:

> This Webpage has a redirect loop

In both cases, the user can't do much (unless corruption is happening on their side, like a mismatch of cache or cookies).

It is important to avoid redirection loops, as they completely break the user experience.

## See also

- [3XX redirection](Web-HTTP-Reference-Status--c471266999.md) response statuses
- [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header
- [window.location](../web-api/Web-API-Window-location--ecdb89d87d.md) property for redirection using JavaScript
