---
title: MDN — Set-Login header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Login
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f378d8718f5e3b17bd12819af7c3102c8814d2f75a33249b6657f39c93a1361d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — Set-Login header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) · [Identity provider integration with FedCM](../web-api/Web-API-FedCM_API-IDP_integration--8aa98439fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Login) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/set-login/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/set-login/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Set-Login`

## Reference text

The HTTP **`Set-Login`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is sent by a federated identity provider (IdP) to set its login status, and indicates whether any users are logged into the IdP on the current browser or not.
This is stored by the browser and used by the [FedCM API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) to reduce the number of requests it makes to the IdP as the browser doesn't need to request accounts when there are no users logged in to the IdP.
It also mitigates [potential timing attacks](https://github.com/w3c-fedid/FedCM/issues/447).

The header may be set on any response resulting from a top-level navigation or a same-origin subresource request on the IdP's origin site.
Any interaction with the IdP site may result in this header being set, and the login status being stored by the browser.

See [Update login status using the Login Status API](../web-api/Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more information about FedCM login status.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Set-Login: <status>
```

## Directives

- `<status>`
  - : A string representing the login status to set for the IdP. Possible values are:
    - `logged-in`: The IdP has at least one user account signed in.
    - `logged-out`: All IdP user accounts are currently signed out.

    > [!NOTE]
    > Browsers ignore this header if it contains any other value.

## Examples

```http
Set-Login: logged-in

Set-Login: logged-out
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Login)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Login)

## See also

- [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md)
