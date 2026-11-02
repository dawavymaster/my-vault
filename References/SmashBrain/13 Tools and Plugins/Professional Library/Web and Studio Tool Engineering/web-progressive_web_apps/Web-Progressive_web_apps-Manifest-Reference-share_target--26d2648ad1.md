---
title: MDN — share_target
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d3ed7a1027052c3149382dda10318d587019e58cf926baea0408fe4d05cc623
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 820
upstream_status:
- experimental
---

# MDN — share_target

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](../web-api/Web-API-Cache--8ee2b05d75.md) · [Client: postMessage() method](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md) · [FileReader](../web-api/Web-API-FileReader--1e09fbd27a.md) · [IndexedDB API](../web-api/Web-API-IndexedDB_API--e275a22abb.md) · [Navigator: share() method](../web-api/Web-API-Navigator-share--613cd9b4ac.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/share_target/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/share_target/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.share_target`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target)

The `share_target` manifest member allows installed [Progressive Web Apps](https://developer.mozilla.org/en-US/docs/Glossary/Progressive%20Web%20Apps) (PWAs) to be registered as a share target in the system's share dialog.

Once registered and installed, a PWA that uses the Web Share Target API acts as a content sharing target, along with typical system share targets like email, messengers, and other native apps that can receive shared content.

> [!NOTE]
> If you want to share data using the Web Share API, see [Web Share API](../web-api/Web-API-Web_Share_API--45f4188d0d.md) and [`navigator.share()`](../web-api/Web-API-Navigator-share--613cd9b4ac.md).

## Values

The value of the `share_target` member is an object that defines how an application can receive shared data. This object may contain the following properties (`action` and `params` are required):

- `action`
  - : The URL for the web share target.
- `enctype` *[optional]*
  - : The encoding of the share data when a [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request is used. Ignored with [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) requests.
- `method` *[optional]*
  - : The [HTTP request method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) to use. Either [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) or [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md). Use `POST` if the shared data includes binary data like image(s), or if it changes the target app, for example, if it creates a data point like a bookmark.
- `params`
  - : An object to configure the share parameters. The object keys correspond to the [`data` object in `navigator.share()`](../web-api/Web-API-Navigator-share--613cd9b4ac.md). The object values can be specified and will be used as query parameters:
    - `title` *[optional]*: Name of the query parameter to use for the title of the document being shared.
    - `text` *[optional]*: Name of the query parameter for the text (or body) of the message being shared.
    - `url` *[optional]*: Name of the query parameter for the URL to the resource being shared.
    - `files` *[optional]*: An object (or an array of objects) defining which files are accepted by the share target. The object requires the following properties:
      - `name`: Name of the form field used to share files.
      - `accept`: A string (or an array of strings) of accepted MIME types or file extensions.

## Examples

### Receiving share data using GET

A share target can be registered using the following `share_target` manifest member:

```json
{
  "share_target": {
    "action": "/shared-content-receiver/",
    "method": "GET",
    "params": {
      "title": "name",
      "text": "description",
      "url": "link"
    }
  }
}
```

When a user selects your app in the system's share dialog, your PWA is launched, and a `GET` HTTP request is made to the provided URL including the specified query parameters. It will look like this: `/shared-content-receiver/?name=a+shared+name&description=a+shared+description&link=https%3A%2F%2Fexample.com%2F`.

The [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) interface can be useful to handle the shared data in your application and do something with it.

```js
const sharedName = url.searchParams.get("name");
const sharedDescription = url.searchParams.get("description");
const sharedLink = url.searchParams.get("link");
```

### Receiving share data using POST

If the share request includes one or multiple files or causes a side effect in your application, the HTTP [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method should be used. For example, if your application receives images for further processing or wants to save a shared link as a bookmark in your database.

```json
{
  "share_target": {
    "action": "/save-bookmark/",
    "method": "POST",
    "enctype": "multipart/form-data",
    "params": {
      "url": "link"
    }
  }
}
```

You can either handle `POST` share data using server-side code, or, to provide a better experience for offline users, a `fetch` event listener can be used to intercept the HTTP request which allows you to access the data in a [service worker](../web-api/Web-API-Service_Worker_API--dd1581f80f.md).

```js
self.addEventListener("fetch", (event) => {
  // Regular requests not related to Web Share Target.
  if (event.request.method !== "POST") {
    event.respondWith(fetch(event.request));
    return;
  }

  // Requests related to Web Share Target.
  event.respondWith(
    (async () => {
      const formData = await event.request.formData();
      const link = formData.get("link") || "";
      // Instead of the original URL `/save-bookmark/`, redirect
      // the user to a URL returned by the `saveBookmark()`
      // function, for example, `/`.
      const responseUrl = await saveBookmark(link);
      return Response.redirect(responseUrl, 303);
    })(),
  );
});
```

The `POST` request is then ideally replied with an HTTP [303 See Other](../web-http/Web-HTTP-Reference-Status-303--50871266bf.md) redirect to avoid multiple `POST` requests from being submitted if a page refresh was initiated by the user, for example.

### Receiving shared files

To accept shared files, the HTTP method must be `POST`, the `enctype` must be `multipart/form-data`, and a `files` entry defining the types of accepted files must be provided.

Files must have a `name` property, and the `accept` property must specify accepted MIME types or file extensions. It's probably a good idea to define both, since operating systems might differ in which they prefer.

```json
{
  "share_target": {
    "action": "/file-collector",
    "method": "POST",
    "enctype": "multipart/form-data",
    "params": {
      "title": "name",
      "text": "description",
      "url": "link",
      "files": [
        {
          "name": "lists",
          "accept": ["text/csv", ".csv"]
        },
        {
          "name": "photos",
          "accept": ["image/svg+xml", ".svg"]
        }
      ]
    }
  }
}
```

To handle shared file data, see the `POST` example above and the [`FileReader`](../web-api/Web-API-FileReader--1e09fbd27a.md) API to read the files. In order to get the files from the service worker context over to client contexts, one solution is to temporarily write the files to the [`Cache`](../web-api/Web-API-Cache--8ee2b05d75.md) or [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md) and then notify its clients using [`Client.postMessage()`](../web-api/Web-API-Client-postMessage--35ddb7bbbd.md).

## Security & Privacy

Your PWA can only act as a web share target if it has been installed. See also [How to make PWAs installable](Web-Progressive_web_apps-Tutorials-js13kGames-Installable_PWAs--875300ca72.md).

Similar to HTML form submissions, you should be cautious about data that is sent to your application via the share target. Be sure to validate incoming data before using it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target)
