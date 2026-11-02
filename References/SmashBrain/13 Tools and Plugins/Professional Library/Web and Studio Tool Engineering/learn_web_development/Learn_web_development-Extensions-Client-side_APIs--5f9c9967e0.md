---
title: MDN — Client-side web APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6201ce2386be88f2d2de875ed962b4b032fa0806b033bc0d87535281b5fbc7aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 526
---

# MDN — Client-side web APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [DOM scripting introduction](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md) · [Making network requests with JavaScript](Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [JavaScript object basics](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/client-side_apis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/client-side_apis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Extensions/Client-side_APIs/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs)

**Application Programming Interfaces** (**APIs**) are programming features for manipulating different aspects of the browser and operating system the site is running on, or manipulating data from other websites or services. This module covers common aspects of some of the most common classes of Web APIs that we haven't previously covered in any kind of detail, providing a useful grounding for those who want to go deeper into browser API usage.

## Prerequisites

Before starting this module, You should really have learned the fundamentals of [JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md), especially [JavaScript object basics](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) and core API coverage such as [DOM scripting](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md) and [Network requests](Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md).

It would also be helpful to have some familiarity with [HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) and [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md).

> [!NOTE]
> If you are working on a computer, tablet, or another device where you can't create files, you can try running the code in an online editor such as [CodePen](https://codepen.io/) or [JSFiddle](https://jsfiddle.net/).

## Tutorials

- [Introduction to web APIs](Learn_web_development-Extensions-Client-side_APIs-Introduction--4f798bb133.md)
  - : First up, we'll start by looking at APIs from a high level — what are they, how do they work, how do you use them in your code, and how are they structured? We'll also take a look at what the different main classes of APIs are, and what kind of uses they have.
- [Video and audio APIs](Learn_web_development-Extensions-Client-side_APIs-Video_and_audio--b2de8b8a5e.md)
  - : HTML comes with elements for embedding rich media in documents — [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) — which in turn come with their own APIs for controlling playback, seeking, etc. This article shows you how to do common tasks such as creating custom playback controls.
- [Drawing graphics](Learn_web_development-Extensions-Client-side_APIs-Drawing_graphic--b28ecda5fe.md)
  - : The browser contains some very powerful graphics programming tools, from the Scalable Vector Graphics ([SVG](../web-svg/Web-SVG--08f1599d21.md)) language, to APIs for drawing on HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements, (see [The Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) and [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)). This article provides an introduction to the Canvas API, and further resources to allow you to learn more.
- [Client-side storage](Learn_web_development-Extensions-Client-side_APIs-Client-side_sto--1fcb527607.md)
  - : Modern web browsers feature a number of different technologies that allow you to store data related to websites and retrieve it when necessary allowing you to persist data long term, save sites offline, and more. This article explains the very basics of how these work.
- [Third-party APIs](Learn_web_development-Extensions-Client-side_APIs-Third_party_API--c619f0c6ee.md)
  - : The APIs we've covered so far are built into the browser, but not all APIs are. Many large websites and services such as Google Maps, Facebook, PayPal, etc. provide APIs allowing developers to make use of their data or services (e.g., displaying custom Google Maps on your site, or using Facebook login to log in your users). This article looks at the difference between browser APIs and third-party APIs and shows some typical uses of the latter.

[MDN NextMenu — Learn_web_development/Extensions/Client-side_APIs/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs)
