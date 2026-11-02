---
title: 'MDN — Content-Security-Policy: sandbox directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/sandbox
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96d802d549b4510d21a185481c075912e18cf555cd427ee591646404284cb425
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 613
---

# MDN — Content-Security-Policy: sandbox directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Navigator: registerProtocolHandler() method](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md) · [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md) · [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: confirm() method](../web-api/Web-API-Window-confirm--1dc5ec746e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/sandbox) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/sandbox/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/sandbox/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.sandbox`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`sandbox`** directive enables a sandbox for the requested resource similar to the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) [`sandbox`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute.
It applies restrictions to a page's actions including preventing popups, preventing the execution of plugins and scripts, and enforcing a same-origin policy.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>1.1 / 2</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Document directive](https://developer.mozilla.org/en-US/docs/Glossary/Document%20directive)</td>
    </tr>
    <tr>
      <th colspan="2" scope="row">
        This directive is not supported in the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element or by the [Content-Security-policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) header field.
      </th>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: sandbox;
Content-Security-Policy: sandbox <value>;
```

where `<value>` can optionally be one of the following values:

- `allow-downloads`
  - : Allows downloading files through an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element with the [download](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute, as well as through the navigation that leads to a download of a file.
    This works regardless of whether the user clicked on the link, or JS code initiated it without user interaction.
- `allow-forms`
  - : Allows the page to submit forms. If this keyword is not used, form will be displayed as normal, but submitting it will not trigger input validation, sending data to a web server or closing a dialog.
- `allow-modals`
  - : Allows the page to open modal windows by [Window.alert()](../web-api/Web-API-Window-alert--b0356be752.md), [Window.confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md), [Window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print) and [Window.prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md), while opening a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) is allowed regardless of this keyword. It also allows the page to receive [BeforeUnloadEvent](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent) event.
- `allow-orientation-lock`
  - : Lets the resource [lock the screen orientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/lockOrientation).
- `allow-pointer-lock`
  - : Allows the page to use the [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md).
- `allow-popups`
  - : Allows popups (created, for example, by [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md) or `target="_blank"`).
    If this keyword is not used, popup display will silently fail.
- `allow-popups-to-escape-sandbox`
  - : Allows a sandboxed document to open new windows without forcing the sandboxing flags upon them. This will allow, for example, a third-party advertisement to be safely sandboxed without forcing the same restrictions upon the page the ad links to.
- `allow-presentation`
  - : Allows embedders to have control over whether an iframe can start a [presentation session](https://developer.mozilla.org/en-US/docs/Web/API/PresentationRequest).
- `allow-same-origin`
  - : Allows a sandboxed resource to retain its [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).
    A sandboxed resource is otherwise treated as being from an [opaque origin](../glossary/Glossary-Origin--63ebd9f4a6.md), which ensures that it will always fail [same-origin policy](https://developer.mozilla.org/en-US/docs/Glossary/same-origin%20policy) checks, and hence cannot access [`localstorage` and `document.cookie`](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) and some JavaScript APIs.
    The [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) of sandboxed resources without the `allow-same-origin` keyword is `null`.
- `allow-scripts`
  - : Allows the page to run scripts (but not create pop-up windows). If this keyword is not used, this operation is not allowed.
- `allow-storage-access-by-user-activation` *[experimental]*
  - : Lets the resource request access to the parent's storage capabilities with the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md).
- `allow-top-navigation`
  - : Lets the resource navigate the top-level browsing context (the one named `_top`).
- `allow-top-navigation-by-user-activation`
  - : Lets the resource navigate the top-level browsing context, but only if initiated by a user gesture.
- `allow-top-navigation-to-custom-protocols`
  - : Allows navigations to non-`http` protocols built into browser or [registered by a website](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md). This feature is also activated by `allow-popups` or `allow-top-navigation` keyword.

> [!NOTE]
> The `allow-top-navigation` and related values only make sense for embedded documents (such as child iframes). For standalone documents, these values have no effect, as the top-level browsing context is the document itself.

## Examples

```http
Content-Security-Policy: sandbox allow-scripts;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/sandbox)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/sandbox)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [`sandbox`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
  elements
