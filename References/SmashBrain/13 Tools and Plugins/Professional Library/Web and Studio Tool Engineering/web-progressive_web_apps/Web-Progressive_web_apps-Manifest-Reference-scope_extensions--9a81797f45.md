---
title: MDN — scope_extensions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope_extensions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5db51c3fee211a332fe27f0d18e5450dff5462897395d3101c61db1a513a4812
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 421
upstream_status:
- experimental
---

# MDN — scope_extensions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [id](Web-Progressive_web_apps-Manifest-Reference-id--7bcb762e14.md) · [scope](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope_extensions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/scope_extensions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/scope_extensions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.scope_extensions`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope_extensions)

The `scope_extensions` manifest member is used to extend the scope of a web app to include other origins. This allows multiple domains to be presented as a single web app.

## Syntax

```json
"scope_extensions": [
  { "type": "origin", "origin": "https://support.example.com"},
  { "type": "origin", "origin": "https://shop.example.com"},
  { "type": "origin", "origin": "https://example.de"},
  { "type": "origin", "origin": "https://example.co.uk"}
]
```

### Values

- `scope_extensions`
  - : An array of objects each containing the following properties:
    - `type`
      - : A string defining the type of scope extension. This is currently always `origin`, but future extensions may add other types.
    - `origin`
      - : A string representing an origin that the web app wishes to extend its scope to.

## Description

The `scope_extensions` manifest member can extend the scope of a web app to include other origins. Typical use cases include:

- Different subdomains for content or functionality, for example `https://support.example.com`, `https://shop.example.com`, `https://maps.example.com`, `https://auth.example.com`.
- Different subdomains for language/locale, for example `https://uk.example.com`, `https://de.example.com`, `https://jp.example.com`, `https://no.example.com`.
- Related independent domains, for example `https://example.jp`, `https://my-example.com`, `https://my-partner-site.com`, `https://example.slack.com`.

The main web app (for example, `https://example.com`) needs to include the origins it wishes to include in its scope inside its `scope_extensions` manifest member:

```json
{
  "scope_extensions": [
    { "type": "origin", "origin": "https://example.jp" },
    { "type": "origin", "origin": "https://my-example.com" },
    { "type": "origin", "origin": "https://my-partner-site.com" },
    { "type": "origin", "origin": "https://example.slack.com" }
  ]
}
```

### Opt-in via a .well-known file

To opt-in to the association, the sites whose origins are specified as in-scope inside the web app's `scope_extensions` manifest member need to include a [.well-known](https://en.wikipedia.org/wiki/Well-known_URI) file called `web-app-origin-association` at a relative URL of `/.well-known/web-app-origin-association`. This must contain a JSON structure that includes one or more properties whose keys are equal to the [`id`](Web-Progressive_web_apps-Manifest-Reference-id--7bcb762e14.md) manifest members of each web app the site is opting into the scope of.

For example:

```json
{
  "https://example.com": {
    "scope": "/"
  },
  "https://beta.example.com": {
    "scope": "/"
  }
}
```

The value of each property is an object containing a `scope` property with a value specifying the exact path that will be in-scope for the referencing web app.

> [!NOTE]
> It is not possible to specify different scopes for the same web app — you can't include multiple entries for the same key.

### Effect of `scope_extensions`

Once the origins included in the web app's `scope_extensions` are successfully opted-in, you can then link to locations within the scope of those origins, and when the links are followed the locations will appear in the app window in just the same way as locations inside the web app's own scope.

If you follow a link to a location not in the web app's scope, it will appear as an external location, as expected.

## Examples

Take a sample web app located at `https://example.com/app`:

```json
{
  "id": "https://example.com/app",
  "name": "My App",
  "icons": [
    {
      "src": "icon/hd_hi",
      "sizes": "128x128"
    }
  ],
  "start_url": "/app/index.html",
  "scope": "/app",
  "display": "standalone",
  "scope_extensions": [
    { "type": "origin", "origin": "https://example.co.uk" },
    { "type": "origin", "origin": "https://help.example.com" }
  ]
}
```

To opt-in to the app's scope, `https://example.co.uk` and `https://help.example.com` would need to include a `/.well-known/web-app-origin-association` that looks like this:

```json
{
  "https://example.com/app": {
    "scope": "/"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope_extensions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/scope_extensions)

## See also

- [`scope`](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) manifest member
