---
title: MDN — State Partitioning
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67cee037a45155042aea958d5eeaa7e361d9ab76ade963231e6f2c070f6e3184
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1726
---

# MDN — State Partitioning

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Preflight request](../glossary/Glossary-Preflight_request--5afe41706c.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [BroadcastChannel](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md) · [Cache](../web-api/Web-API-Cache--8ee2b05d75.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Document: requestStorageAccess() method](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/state_partitioning/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/privacy/guides/state_partitioning/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**State Partitioning** is a broad effort by Mozilla to rework how Firefox manages client-side state (i.e., data stored in the browser) to mitigate the ability of websites to abuse state for cross-site tracking, i.e., via [third-party cookies](Web-Privacy-Guides-Third-party_cookies--7440c9be01.md).

This effort aims to achieve that by providing a partitioned storage location to every website a user visits.
This article gives an overview of the mechanism, lists the affected APIs and explains how to debug affected sites.

From Firefox 103, State Partitioning is turned on by default.

## Motivation

### Cross-site tracking using shared state

Browsers traditionally key client-side state by the origin (or sometimes registrable domain) of the location a resource was loaded from.
For example, the cookies, localStorage objects, and caches available to an iframe loaded from `https://example.com/hello.html` will be keyed by `example.com`.
This is true regardless of whether the browser is currently loading resources from that domain as _first-party_
resources or as embedded _third-party_ resources.
Trackers have taken advantage of this cross-site state to store user identifiers and access them across websites.
The example below shows how `example.com` can use its cross-site state (in this instance, cookies) to track a user across its own site as well as `A.example` and `B.example`.

[Source image: An example of cross-site state](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning/example-cross-site-state.png)

### Past approaches to blocking cross-site tracking

Firefox's past cookie policies attempt to mitigate tracking by blocking access to some storage APIs (e.g., cookies and localStorage) for certain domains under certain conditions.
For example, our "block all third-party cookies" policy will prevent all domains from accessing certain storage APIs when loaded in a third-party context.
Our current [default cookie policy](Web-Privacy-Guides-Storage_Access_Policy--18da4e8f02.md) blocks access in a third-party context only for domains classified as trackers.

## State Partitioning

State Partitioning is a different approach to preventing cross-site tracking.
Rather than block access to certain stateful APIs in a third-party context, Firefox provides embedded resources with a separate storage bucket for every top-level website.
More specifically, Firefox double-keys all client-side state by the [origin](https://html.spec.whatwg.org/multipage/browsers.html#origin) of the resource being loaded and by the top-level [site](https://html.spec.whatwg.org/multipage/browsers.html#site).
In most instances, the top-level site is the scheme and [registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/registrable%20domain) of the top-level page being visited by the user.

In the example below `example.com` is embedded in `A.example` and `B.example`.
However, since storage is partitioned, there are three distinct storage buckets (instead of one).
The tracker can still access storage, but since every storage bucket is additionally keyed under the top-level site, the data it has access to on A will be different from the data on B.
This will prevent a tracker from storing an identifier in their cookies when visited directly and then retrieving that identifier when embedded in other websites.

[Source image: An example of state partitioning](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/State_Partitioning/example-state-partitioning.png)

## Standardization

The [Privacy Community Group](https://privacycg.github.io/) has a Work Item for [Client-Side Storage Partitioning](https://privacycg.github.io/storage-partitioning/).
This serves as an overview of the standardization efforts for storage partitioning in the individual standards affected.
We intend to align our state partitioning implementation with these efforts as the Work Item is standardized.

### Status of partitioning in Firefox

- [**Network Partitioning**](#network_partitioning): Enabled by default for all users since Firefox 85.
- [**Dynamic Partitioning**](#dynamic_partitioning): Enabled by default for all users since Firefox 103. Prior to that:
  - Since Firefox 86: Enabled for users that have ["Strict" privacy protections](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop#w_strict-enhanced-tracking-protection) enabled.
  - Since Firefox 90: Enabled in private browsing.

## Static partitioning

### Storage partitioning

To prevent JavaScript-accessible storage APIs from being used for cross-site tracking, accessible storage is partitioned by top-level site.
This mechanism means that, generally, a third-party embedded in one top-level site cannot access data stored under another top-level site.

### Storage APIs

- [localStorage](../web-api/Web-API-Window-localStorage--1597ace4bb.md)
- [sessionStorage](../web-api/Web-API-Window-sessionStorage--2a5de93eb9.md)
- [DOM Cache](../web-api/Web-API-Cache--8ee2b05d75.md)
- [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md)
- [Broadcast Channel](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md)
- [Shared Workers](../web-api/Web-API-SharedWorker--7e151cc5c5.md)
- [Service Workers](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)

### Network partitioning

Networking-related APIs are not intended to be used for websites to store data, but they can be [abused](https://blog.mozilla.org/security/2021/01/26/supercookie-protections/) for cross-site tracking.
As such, the following network APIs and caches are **permanently** partitioned by the top-level site.

> [!NOTE]
> Network Partitioning is permanent.
> Websites can't control or relax these restrictions.

### Network APIs

- [HTTP Cache](../web-http/Web-HTTP-Guides-Caching--c7a858d8c2.md)
- Image Cache
- Favicon Cache
- Connection Pooling
- Script Cache
- Stylesheet Cache
- [DNS](https://developer.mozilla.org/en-US/docs/Glossary/DNS)
- HTTP Authentication
- [Alt-Svc](../web-http/Web-HTTP-Reference-Headers-Alt-Svc--dc67e81f05.md)
- Speculative Connections
- Fonts & Font Cache
- [HSTS](../web-http/Web-HTTP-Reference-Headers-Strict-Transport-Security--38513622aa.md)
- OCSP
- Intermediate CA Cache
- TLS Client Certificates
- TLS Session Identifiers
- Prefetch
- Preconnect
- [CORS-preflight](../glossary/Glossary-Preflight_request--5afe41706c.md) Cache
- WebRTC deviceID
- [Backward/forward cache (bfcache)](../glossary/Glossary-bfcache--a2bd9f1ffa.md)

## Dynamic partitioning

Generally, if accessible storage is partitioned by top-level site, access to a third-parties unpartitioned cookies can still be granted if the Storage Access API is supported:

- using the [Storage Access API](#storage_access_api).
- automatically, such as for third-parties providing federated login.

Details about automatic grants are provided in the [Storage Access Heuristics](#storage_access_heuristics) section.

### Dynamically-partitioned APIs

- [Cookies](../web-api/Web-API-Document-cookie--d7837dab31.md)

### Storage access heuristics

To improve web compatibility, Firefox currently includes some heuristics to grant unpartitioned access to cookies automatically to third parties that receive user interaction.
These heuristics are intended to allow some third-party integrations that are common on the web to continue to function.

> [!WARNING]
> Storage access heuristics are a transitional feature meant to prevent website breakage.
> They should not be relied upon for current and future web development.

#### Opener Heuristic

When a partitioned third-party opens a pop-up window that has [opener access](../web-api/Web-API-Window-opener--18af04cafb.md) to the originating document and the user interacts with that popup, the third-party is granted storage access to its embedder for 30 days.

#### Navigation Heuristic

Let's say a site hosted at `a.example` navigates a user to `b.example` in the same window, the user interacts with `b.example`, then the user is quickly navigated back to `a.example`. In such a case, `b.example` is granted storage access as a third-party on `a.example` for 30 days.

## Storage Access API

Third-party frames may use
[document.requestStorageAccess](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) to request unpartitioned access to cookies through the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md).
Once granted, the requesting party will gain access to its entire first-party cookies (i.e., the cookies it would have access to if visited as a first-party).

> [!WARNING]
> When storage access is granted there may still be references to the partitioned storage.
> However, sites shouldn't rely on being able to use partitioned and unpartitioned cookies at the same time.

## Debugging

We encourage site owners to test their sites, particularly those that rely on third-party content integrations.
There are several features in Firefox to make testing easier.

### Logging

Here is an overview of the messages logged to the web console when interacting with storage in a third-party context.
In the following examples, `a.example` is the top-level site which embeds the third-party frame `b.example`.

| Reason                                                                                                                   | Console Message                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Storage of a third-party frame is partitioned                                                                            | Partitioned cookie or storage access was provided to "b.example" because it is loaded in the third-party context and storage partitioning is enabled. |
| Access to unpartitioned cookies is granted through [Storage access heuristics](#storage_access_heuristics)               | Storage access automatically granted for First-Party isolation "b.example" on "a.example".                                                            |
| Access to unpartitioned cookies is granted via the [StorageAccessAPI](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) | Storage access granted for origin "b.example" on "a.example".                                                                                         |

### Clear third-party storage-access

If a third-party iframe is granted storage access to the parent context, Firefox sets a permission.
To revoke access you can clear the permission via the [Site Information Panel](https://support.mozilla.org/en-US/kb/site-information-panel) in the permissions section under "Cross-site Cookies".

### Test Preferences

> [!WARNING]
> Make sure to set these preferences in a separate Firefox profile or reset them after testing.

#### Disable Web Compatibility Features

Setting `privacy.antitracking.enableWebcompat` to `false` will **disable** all ETP and State Partitioning web-compatibility features.
Disabling these features can be useful when testing, to ensure your website is fully compatible with the State Partitioning mechanism in Firefox, and it does not rely on temporary heuristics.

Features disabled by the pref include:

- [Storage access heuristics](#storage_access_heuristics): Unpartitioned access to cookies can only be acquired via the Storage Access API.
- Automatic storage access grants: [document.requestStorageAccess](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) will always prompt the user.
- [SmartBlock's "unblock on opt-in" feature](https://blog.mozilla.org/security/2021/07/13/smartblock-v2/), which will allow certain trackers when users interact with them.
- Any temporary [anti-tracking exceptions](https://wiki.mozilla.org/Security/Anti_tracking_policy#Temporary_Web_Compatibility_Interventions) granted to websites via the skip-listing mechanism.

#### Disable Heuristics

The following preferences can be used to disable individual storage access heuristics via the [config editor](https://support.mozilla.org/en-US/kb/about-config-editor-firefox):

- Enable / disable the [navigation heuristic](#navigation_heuristic): `privacy.restrict3rdpartystorage.heuristic.navigation`
- Enable / disable the [opener heuristic](#opener_heuristic): `privacy.restrict3rdpartystorage.heuristic.opened_window_after_interaction`

#### Disable Network Partitioning

Network partitioning can be disabled with the `privacy.partition.network_state` pref.

#### Disable Dynamic State Partitioning

To disable dynamic storage partitioning for all sites, you can use the `network.cookie.cookieBehavior` preference:

| Value | Description                                        |
| ----- | -------------------------------------------------- |
| 5     | Partition third-party storage.                     |
| 4     | Reject trackers (Storage partitioning disabled).   |
| 0     | Allow all storage (Storage partitioning disabled). |

Other values of this preference may disable third-party storage entirely.

#### Exempt specific origins from partitioning

Dynamic State Partitioning can also be disabled for specific origins with the `privacy.restrict3rdpartystorage.skip_list` preference.
This pref holds a comma separated list of origins to exempt.
The pref value should follow the following format: `first-party_origin_1,third-party_origin_1;first-party_origin_2,third-party_origin_2;...`.

For example, to disable partitioning for `tracker.example` on `example.com` or `social.example` on `news.example` you would set the pref to the following:

```plain
https://example.com,https://tracker.example;https://news.example,https://social.example
```

You can use `*` as a wildcard for either the first or third party.
For example, to disable partitioning for `videos.example` on all sites, or to disable all partitioning on `unpartitioned.example`, you would set the pref to the following:

```plain
*,https://videos.example;unpartitioned.example,*
```
