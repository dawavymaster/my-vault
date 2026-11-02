---
title: MDN — Privacy primer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Privacy/Privacy_primer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c50e4f2d0303d94c3e3b7d892d17b420ba1ac0c4d41be0f0e2547627d4948dec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1469
---

# MDN — Privacy primer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Site](../glossary/Glossary-Site--1851054942.md) · [Web Storage API](../web-api/Web-API-Web_Storage_API--76be8558d5.md) · [Using HTTP cookies](../web-http/Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [Third-party cookies](Web-Privacy-Guides-Third-party_cookies--7440c9be01.md) · [Federated identity](../web-security/Web-Security-Authentication-Federated_identity--55e2217e06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Privacy/Privacy_primer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/privacy_primer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/privacy_primer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This guide is an introduction to privacy for web developers. It provides an overview of the principles that a website needs to follow in order to respect the privacy of its users.

It is largely based on the principles listed in the [W3C Privacy Principles](https://w3ctag.github.io/privacy-principles/) statement, but unlike that document, this guide covers only principles that apply to web developers, not those that apply to browser developers or standards designers.

It's split into three main sections:

- [Why privacy matters](#why_privacy_matters)
- [Working with a user's personal data](#working_with_personal_data)
- [User recognition and tracking](#user_recognition_and_tracking)

## Why privacy matters

Respecting the privacy of your users is important in the first place because it is, ethically, the right thing to do.

It also enables you to build trust with your users, who will value your services more. Conversely, the bad publicity arising from privacy violations can be very damaging.

Finally, it's very likely that you will be _required_ to follow many of the principles in this article, due to legislation such as the European Union's [General Data Protection Regulation (GDPR)](https://gdpr.eu/) and the [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa).

## Working with personal data

Websites often have a legitimate need to collect and process a user's personal data. To be respectful of a user's privacy, a website must align the data they collect and the way they use it with the user's intentions. That is, they should only collect data that the user intends to share, and they should only use it in the way that the user intends for it to be used.

### Personal data

Personal data is defined in the [General Data Protection Regulation (GDPR)](https://gdpr.eu/article-4-definitions/) as:

> any information relating to an identified or identifiable natural person

This includes:

- Data that can be directly used to identify a person, such as a name, social security number, date of birth, or address.
- Physical attributes, such as height, eye color, or ethnicity.
- Societal data such as religion or political affiliation.
- Any other information that is associated with a person, such as medical, financial, or employment information.

### Requesting personal data

Websites should collect only personal data that the user wishes to provide, and collect only the data that they actually need. For example, a shopping site might allow people to make purchases without creating an account: this means the site doesn't collect as much personal data, and also reduces friction for shoppers.

When requesting data, websites should:

- Clearly explain what they are asking for and how it will be used.
- Design user interfaces that honestly attempt to discover the user's true intent. This means that user interfaces should not attempt to manipulate users into sharing more data than they really intend to, for example by making it easier to share data than not to share it, or by asking users to agree to terms that they could not be expected to understand.

### Using personal data

Websites should use personal data only for the purposes they specified when requesting it.

If possible, before sites use personal data, they should process it in such a way that individual users are not identifiable: this process is called _de-identification_. For example, a site could use and share only data aggregated across many individuals, instead of a collection of individual data points.

Websites should protect the personal data that they collect from unauthorized access by third parties. This typically means that stored personal data should be encrypted, and that personal data should only be transmitted using a secure protocol such as TLS. If unauthorized access is detected, the website should notify the user as soon as possible.

Websites should delete personal data once they no longer need it.

### Allowing users to manage their data

Websites should allow users to manage the personal data that they have provided. This includes the ability to:

- Access, correct, export, and delete any stored personal data.
- Withdraw any consent that they have given about how their data should be used.

Websites should make it as easy for users to perform these actions as it is for them to share their data in the first place. That is, websites should not make it easy for users to share data but hard for them to delete it.

Websites should not retaliate against users who exercise these rights. For example, if a user withdraws consent to the use of their data, and the website then denies access to a service that does not depend on that data, this could be considered retaliation.

### Publishing a privacy policy

Websites should publish a privacy policy to help users understand how the site will use their data. The policy should describe:

- What personal data the site collects.
- How the data will be used.
- Steps the site takes to protect data from unauthorized access.
- Any third parties with which the site will share the data, including a declaration that the site will ask for user consent before sharing.
- The duration for which the site will keep the data before it is deleted.
- How the user can view and manage their data.

## User recognition and tracking

**User recognition** is the act of realizing that an identity belongs to the same person as another identity observed previously. Websites often have a legitimate need to recognize users. For example, a library website needs to be able to show the user which books they have checked out, and to do this they need to know that this user is the same user who checked out those books. Websites typically use [cookies](../web-http/Web-HTTP-Guides-Cookies--2b8b00f01b.md) to implement this.

Recognizing a user is sometimes called _tracking_ a user.

### Tracking techniques

Websites can use various techniques to track users. The W3C document [Unsanctioned Web Tracking](https://www.w3.org/2001/tag/doc/unsanctioned-tracking/) distinguishes two categories of technique:

1. Those that are based on explicit web standards, such as [cookies](../web-http/Web-HTTP-Guides-Cookies--2b8b00f01b.md) or other [client-side storage APIs](../web-api/Web-API-Web_Storage_API--76be8558d5.md).
2. Those that are not, such as [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), that typically exploit information leaked by unrelated Web APIs. This second category constitutes _unsanctioned tracking_.

Websites should **only use techniques in the first category** to track users. The reason for this is that techniques in the first category are visible and can be controlled by users, either directly in the browser or through extensions. For example, a user can see which cookies have been set and can clear them, or an extension can automatically block cookies or clear cookies in certain situations.

Even when individual users don't take advantage of these controls, privacy researchers and advocates can identify and highlight tracking which uses these explicit techniques. This helps the development of tools and regulations that can help protect the privacy of all users.

Unsanctioned tracking is also sometimes called _covert tracking_ to emphasize that it is hidden from user visibility and control.

### Cross-context tracking

Recognition may connect observations in the same context or may connect observations in different contexts. A _context_ is defined subjectively as an environment which users consider to be different from other contexts.

Typically, a context maps to a [site](../glossary/Glossary-Site--1851054942.md), so:

- A site understanding that two separate requests to itself are from the same user typically represents same-context recognition.
- A site understanding that a request to itself is from the same user as a request to a different site typically represents cross-context recognition.

However, this isn't necessarily the case, because the definition of a context is subjective: a user might interpret two sites as a single context. For example, a user might think of "interacting with my bank" as a single context, even if it might involve interacting with multiple sites (for example, `my-bank.example.co.uk` and `my-bank.example.com`).

To respect a user's privacy, **sites should avoid cross-context tracking unless the user intends for it to happen and can control whether it does**.

A good example of a situation in which cross-context tracking is legitimate is [federated login](../web-security/Web-Security-Authentication-Federated_identity--55e2217e06.md), in which a third-party [identity provider](https://developer.mozilla.org/en-US/docs/Glossary/identity%20provider) needs to recognize a user who is trying to sign into a different site. In this situation, the user intends for the third party to recognize them.

Websites typically implement cross-context tracking using [third-party cookies](Web-Privacy-Guides-Third-party_cookies--7440c9be01.md).

### Tracking prevention in web browsers

Most web browsers implement some form of tracking prevention. Although the details are not always the same, tracking prevention policies broadly follow the principles outlined above. That is, browsers try to prevent unsanctioned tracking as much as possible, and all cross-context tracking, except in specific legitimate cases.

This means that, by following the principles listed above, sites can ensure that they work in as many browsers as possible.

## See also

- [Privacy principles](https://w3ctag.github.io/privacy-principles/#dfn-context) (W3C)
- [Learn Privacy](https://web.dev/learn/privacy) (web.dev)
