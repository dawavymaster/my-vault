---
title: MDN — Clickjacking
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Clickjacking
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64f72d196d221437944b4904896be54af4db7297e6c324a7557493319e0d6282
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 680
---

# MDN — Clickjacking

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy: frame-ancestors directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Clickjacking) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/clickjacking/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/clickjacking/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

In a **clickjacking** attack, an attacker tricks the user into interacting with a target site in a way that they didn't intend.

To do this, the attacker creates a decoy site which embeds the user's target site inside an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element. The attacker's site hides the `<iframe>`, and aligns some decoy elements so they appear in the same place as elements in the target site that trigger sensitive actions. When the user tries to interact with these decoy elements, they are inadvertently interacting with the target site instead, and may be tricked into performing actions with the target site which they did not intend.

## A clickjacking example

Suppose the website for the user's bank is `https://my-bank.example.com`. The user typically stays logged into this site. For simplicity we'll say that the site has a page with a button which transfers all the user's funds to the attacker — although this is obviously unrealistic, it's plausible that the site would have some interactive elements that perform some sensitive operation.

[Source image: Screenshot of a bank's website, showing a "Transfer all my money?" button.](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Clickjacking/my-bank.png)

The attacker creates a web page which contains:

- a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element whose contents encourage the user to click it
- an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element embedding the bank's page.

```html
<button id="fake-button">Click here for a free kitten!</button>
<iframe width="800" height="200" src="https://my-bank.example.com"></iframe>
```

In the CSS for the page, the attacker:

- hides the `<iframe>`, for example by setting its [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) to zero
- positions the button so it is in the same place as the "Transfer all your money?" button.

```css
iframe {
  opacity: 0;
}

#fake-button {
  position: absolute;
  top: 185px;
  left: 90px;
}
```

The result looks like this (we have set the `<iframe>` opacity to `0.1`, so you can see the overlay):

[Source image: Screenshot of a clickjacking website, showing the bank's website embedded.](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Clickjacking/attacker.png)

If the user tries to click "Click here for a free kitten!", they will actually be clicking on the invisible "Transfer all your money?" button in the bank's website. If the user is already signed in, then the request that this makes to the bank's server will include the user's real credentials, and the request will succeed.

## Clickjacking defenses

### Restricting embedding

Clickjacking depends on the target website being embedded in the attacker's decoy site inside an `<iframe>`. The main defense is to disallow or at least restrict this capability.

There are two relevant tools here:

- The [`frame-ancestors` directive](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) in a [content security policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md). With this directive, you can control exactly which other documents are allowed to embed yours.
- The [X-Frame-Options](../web-http/Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md) response header. This header is less fine-grained: it just enables you to disable embedding entirely, or allow it only for [same-origin](Web-Security-Defenses-Same-origin_policy--4710be36ce.md) documents.

The `frame-ancestors` directive is a replacement for `X-Frame-Options`. By setting `X-Frame-Options` as well as `frame-ancestors`, you can prevent embedding in browsers that don't support `frame-ancestors`. As [browser support for `frame-ancestors` is very good](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md), this is not a major concern.

If `frame-ancestors` and `X-Frame-Options` are both set, then browsers that support `frame-ancestors` will ignore `X-Frame-Options`.

### Restricting cross-site cookies

As an additional partial mitigation, sites should set the [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) cookie attribute for session cookies to `Lax` or `Strict`. Requests from embedded contexts such as `<iframe>` elements that are not [same-site](../glossary/Glossary-Site--1851054942.md) with the top-level document will not include these cookies, and the server will therefore not treat the request as coming from a logged-in user.

## Defense summary checklist

- Set the [`frame-ancestors`](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) CSP directive and the [X-Frame-Options](../web-http/Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md) HTTP response header, in order to prevent other sites from embedding your site as an `<iframe>`, or to strictly control which sites can embed it.

- Set the [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) cookie attribute for session cookies to `Lax` or `Strict`.

## See also

- [Clickjacking Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html) at [owasp.org](https://owasp.org/)
