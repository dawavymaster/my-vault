---
title: MDN — js13kGames PWA tutorial
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8973f3ca43870410715de063d9786df4b23331a5aecd58805f13fe4607b78b26
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — js13kGames PWA tutorial

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [js13kGames: Progressive web app structure](Web-Progressive_web_apps-Tutorials-js13kGames-App_structure--9239441197.md) · [js13kGames: How to make PWAs installable](Web-Progressive_web_apps-Tutorials-js13kGames-Installable_PWAs--875300ca72.md) · [js13kGames: Progressive loading](Web-Progressive_web_apps-Tutorials-js13kGames-Loading--56d48d4ea9.md) · [js13kGames: Making the PWA work offline with service workers](Web-Progressive_web_apps-Tutorials-js13kGames-Offline_Service_wor--ecbec1730e.md) · [js13kGames: Make PWAs re-engageable using Notifications and Push APIs](Web-Progressive_web_apps-Tutorials-js13kGames-Re-engageable_Notif--43da168cbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/js13kgames/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/js13kgames/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

[MDN Next — Web/Progressive_web_apps/Tutorials/js13kGames/App_structure](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames)

In this tutorial we will examine the source code of a website that lists information about games submitted to the _A-Frame_ category in the [js13kGames 2017](https://js13kgames.com/2017/) competition. You don't have to think about what the actual content on the website is; the main point is to learn how to use PWA features in your own projects.

If you want to jump ahead, the tutorial chapters are as follows:

1. [Progressive web app structure](Web-Progressive_web_apps-Tutorials-js13kGames-App_structure--9239441197.md)
2. [Offline support using service workers](Web-Progressive_web_apps-Tutorials-js13kGames-Offline_Service_wor--ecbec1730e.md)
3. [Making PWAs installable](Web-Progressive_web_apps-Tutorials-js13kGames-Installable_PWAs--875300ca72.md)
4. [Using Notifications and Push APIs](Web-Progressive_web_apps-Tutorials-js13kGames-Re-engageable_Notif--43da168cbc.md)
5. [Progressive loading](Web-Progressive_web_apps-Tutorials-js13kGames-Loading--56d48d4ea9.md)

You can [see this app in action](https://mdn.github.io/pwa-examples/js13kpwa/) online, and the source code is [available on GitHub](https://github.com/mdn/pwa-examples/tree/main/js13kpwa). We'll be examining this code carefully over the course of this tutorial.
Let's start by looking at the structure of our example app.

[MDN Next — Web/Progressive_web_apps/Tutorials/js13kGames/App_structure](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames)
