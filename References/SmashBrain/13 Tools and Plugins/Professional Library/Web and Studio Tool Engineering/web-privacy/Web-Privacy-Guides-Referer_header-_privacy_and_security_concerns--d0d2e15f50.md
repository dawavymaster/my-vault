---
title: 'MDN — Referer header: Privacy and security concerns'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Referer_header:_privacy_and_security_concerns
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20692f101c2226fa8f054274fc9b97575aad5933ecba40280558069657416b10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 641
---

# MDN — Referer header: Privacy and security concerns

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Referer_header:_privacy_and_security_concerns) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/referer_header_colon__privacy_and_security_concerns/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/referer_header_colon__privacy_and_security_concerns/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

There are privacy and security risks associated with the [Referer HTTP header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md). This article describes them, and offers advice on mitigating those risks.

## The referrer problem

The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) (sic) header contains the address of a request (for example, the address of the previous web page from which a link to the currently requested page was followed, or the address of a page loading an image or other resource). This has many fairly innocent uses, including analytics, logging, or optimized caching. However, there are more problematic uses such as tracking or stealing information, or even just side effects such as inadvertently leaking sensitive information.

For example, consider a "reset password" page with a social media link in a footer. If the link was followed, depending on how information was shared the social media site may receive the reset password URL and may still be able to use the shared information, potentially compromising a user's security.

By the same logic, an image from a third-party site embedded in your page could result in sensitive information being leaked to the third party. Even if security is not compromised, the information may not be something the user wants shared.

## How can we fix this?

Much of this risk can be mitigated by sensible design of applications. A sensible application would remove such risks by making single-use password reset URLs, or combining them with a unique user token. The risk can also be reduced by transmitting sensitive data in more secure ways.

You should use [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) rather than [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) wherever possible, to avoid passing sensitive data to other locations via URLs.

You should always use [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS) for your sites. This has many security advantages, including the fact that HTTPS sites will never transmit referrer information to non-HTTPS sites. This advice is less relevant now that most of the web is using HTTPS, but it is still a worthy consideration.

In addition, you should consider removing any third-party content (e.g., social networking widgets embedded in [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) from secure areas of your website, like password reset pages, payment forms, login areas, etc.

You can also mitigate such risks using:

- The [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header on your server to control what information is sent through the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header. For example, a directive of `no-referrer` would omit the Referer header entirely.
- The `referrerpolicy` attribute on HTML elements that are in danger of leaking such information (such as [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) and [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)). This can for example be set to `no-referrer` to stop the `Referer` header being sent altogether.
- The [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute set to [`noreferrer`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noreferrer) on HTML elements that are in danger of leaking such information (such as [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) and [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)).
- A [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element with a [name](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) of `referrer` and the content set to `no-referrer` to disable the Referer header for the whole document. See [Referrer-Policy Integration with HTML](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md).
- The [Exit page](https://geekthis.net/post/hide-http-referer-headers/#exit-page-redirect) technique.

Security-conscious server-side frameworks tend to have built-in mitigations for such problems, for example:

- [Security in Django](https://docs.djangoproject.com/en/stable/topics/security/) (especially see [Cross-site request forgery (CSRF) protection](https://docs.djangoproject.com/en/stable/topics/security/#cross-site-request-forgery-csrf-protection)).
- [Helmet referrer-policy](https://github.com/helmetjs/helmet/tree/main/middlewares/referrer-policy) — middleware for setting Referrer-Policy in Node.js/Express apps (see also [Helmet](https://github.com/helmetjs) for more security provisions).

## Policy and requirements

It would make sense to write a set of security and privacy requirements for your project team(s) that specify usage of such features to mitigate the associated risks. You should enlist the help of a web security expert to write these requirements, and consider both user needs and welfare, as well as other issues like policy and regulation enforced by legislation such as the [EU General Data Protection Regulation](https://gdpr.eu/) (GDPR).

## See also

- [Mozilla security team guidelines on Referrer-Policy](https://infosec.mozilla.org/guidelines/web_security.html#referrer-policy)
