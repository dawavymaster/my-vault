---
title: MDN — Privacy sandbox
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 717f695c941198f8026d7ad37d5bf63e3328da90420377c5df955cae8864d1db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 686
---

# MDN — Privacy sandbox

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) · [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Bounce tracking mitigations](Web-Privacy-Guides-Bounce_tracking_mitigations--3062eaedcb.md) · [Cookies Having Independent Partitioned State (CHIPS)](Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/privacy_sandbox/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/privacy_sandbox/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Google's **privacy sandbox** project is a series of proposals to satisfy cross-site use cases without requiring third-party cookies or other tracking mechanisms, preparing for a future web in which third-party cookies have been removed. Themes include identity and tracking protection, more privacy-respecting ad solutions, preventing covert tracking, and safely sharing data across browsing contexts.

> [!WARNING]
> Some of these features are currently opposed by one or more browser vendors.
> See specific API entry points for more details.

> [!NOTE]
> Google Chrome deprecated some of Privacy Sandbox features and suspended enrollment of new organizations into Privacy Sandbox console. Some Privacy Sandbox features require enrollment. See [enrollment](#enrollment) section for details.

## Supported features

- [Bounce tracking mitigations](Web-Privacy-Guides-Bounce_tracking_mitigations--3062eaedcb.md)
  - : Bounce tracking mitigations protect users against bounce tracking by identifying tracker sites via a heuristic and periodically deleting cookies and other state data associated with them.
- [Cookies Having Independent Partitioned State (CHIPS)](Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md)
  - : Also known as **partitioned cookies**, CHIPS allows developers to opt a cookie into partitioned storage, with a separate cookie jar per top-level site.
- [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md)
  - : Provides a mechanism for conveying trust in a user's authenticity from one browsing context to another, without sharing the user's identity or allowing their activity across websites to be tracked.

## Deprecated Privacy sandbox features

- [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) *[deprecated]*
  - : Enables developers to measure conversions — for example when a user clicks an ad embedded on one site and then proceeds to purchase the item over on the vendor's site — and then access reports on those conversions. It does this without relying on third-party tracking cookies.
- Protected Audience API *[deprecated]*
  - : Since Chrome 152, all calls to Protected Audience API throw errors or return placeholder information. Chrome will remove API stubs at a later date. Protected Audience API enabled on-device ad auctions to serve remarketing and custom audiences, without cross-site third-party tracking.
- Private Aggregation API *[deprecated]*
  - : Since Chrome 152, Private Aggregation API is unreachable. Prior to removal, Private Aggregation API provided aggregating and reporting on cross-site data in a privacy-preserving manner. With Private Aggregation, developers could generate aggregate data reports using data from Protected Audience and cross-site data from Shared Storage API.
- [Shared Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Shared_Storage_API) *[deprecated]*
  - : Since Chrome 152, all calls to Shared Storage API throw errors or return placeholder information. Chrome will remove API stubs at a later date. A client-side storage mechanism that enables unpartitioned, cross-site data access while preserving privacy (i.e., without relying on tracking cookies). Shared Storage API could be used in conjunction with Private Aggregation API to generate aggregate data reports from cross-site data.
- [Fenced Frame API](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API) *[deprecated]*
  - : Provides functionality for controlling content embedded in [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe) elements, which enable content to be embedded while solving the privacy issues of [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s.
- [Related website sets](https://privacysandbox.google.com/cookies/related-website-sets-integration) *[deprecated]*
  - : A mechanism for a company to declare relationships between different sites. Supporting browsers will then allow limited third-party cookie access across those sites for specific purposes, via the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md).
- [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) *[deprecated]*
  - : Provides a mechanism for developers to implement use cases such as **interest-based advertising (IBA)** based on topics collected by the browser as the user navigates different pages, rather than collected by the developer by tracking the user's journey around different sites with third-party cookies.

## Enrollment

Google deprecated some Privacy Sandbox features and suspended enrollment of new websites and organizations into the Privacy Sandbox Console.

### Features requiring enrollment

The following features require enrollment to be usable:

- [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) *[deprecated]*
- Protected Audience API *[deprecated]*
- Private Aggregation API *[deprecated]*
- [Shared Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Shared_Storage_API) *[deprecated]*
- [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) *[deprecated]*

The documentation of each feature includes more details on exactly which sub-features will fail if enrollment is not completed, and how.

## See also

- [The Privacy Sandbox](https://privacysandbox.google.com/) on privacysandbox.google.com
