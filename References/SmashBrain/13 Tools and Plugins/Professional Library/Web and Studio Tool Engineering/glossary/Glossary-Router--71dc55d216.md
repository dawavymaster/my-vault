---
title: MDN — Router
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Router
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6aa0ec475d1cb9d8c5af0e21a52ac57c6ef081d8e23d55dadcf53fc108d0a50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — Router

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [API](Glossary-API--8158c5fcfb.md) · [Packet](Glossary-Packet--e2410585e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Router) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/router/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/router/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

On the web, the term **router** can refer to different concepts depending on the context:

- For the network layer, a router is a networking device that decides where to direct [data packets](Glossary-Packet--e2410585e1.md).
- For a [single-page application (SPA)](https://developer.mozilla.org/en-US/docs/Glossary/SPA) in the application layer, a router is a library that decides what web page is presented by a given [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL). This middleware module is used for all URL functions, as these are given a path to a file that is rendered to open the next page.

  The concept of routing in SPAs has evolved significantly over the years. See the [hash routing](https://developer.mozilla.org/en-US/docs/Glossary/hash%20routing) glossary entry to learn more.

- In the implementation of an [API](Glossary-API--8158c5fcfb.md) in a service layer, a router is a software component that parses a request and directs or routes the request to various handlers within a program. The router code usually accepts a response from the handler and facilitates its return to the requester.

## See also

- For the network layer context, see [Router (computing)](https://en.wikipedia.org/wiki/Router_(computing)) on Wikipedia.
- In the application layer context, most of the popular SPA frameworks include built-in routing libraries, such as:
  - [Angular router](https://angular.dev/guide/routing/common-router-tasks)
  - [React router](https://reactrouter.com/)
  - [Vue router](https://router.vuejs.org/)
