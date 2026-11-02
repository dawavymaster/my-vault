---
title: MDN — Synthetic monitoring
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Synthetic_monitoring
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b109102ea3917a078ed30f8d35a6297be6f701df1e698a95dc366b0a59130d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Synthetic monitoring

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance Monitoring: RUM vs. synthetic monitoring](../web-performance/Web-Performance-Guides-Rum-vs-Synthetic--a2c989e3e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Synthetic_monitoring) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/synthetic_monitoring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/synthetic_monitoring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Synthetic monitoring** involves monitoring the performance of a page in a 'laboratory' environment, typically with automation tooling in an environment that is as consistent as possible.

With a consistent baseline, synthetic monitoring is good for measuring the effects of code changes on performance. However, it doesn't necessarily reflect what users are experiencing.

Synthetic Monitoring involves deploying scripts to simulate the path an end-user might take through a web application, reporting back the performance of the simulator experiences. Examples of popular synthetic monitoring tools include [WebPageTest](https://www.webpagetest.org/) and [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/). The traffic measured is not of your actual users, but rather synthetically generated traffic collecting data on page performance.

Unlike [RUM](https://developer.mozilla.org/en-US/docs/Glossary/Real%20User%20Monitoring), synthetic monitoring provides a narrow view of performance that doesn't account for user differences, making it useful in getting basic data about an application's performance and spot-checking performance in development environments. Combined with other tools, such as network throttling, can provide excellent insight into potential problem areas.

## See also

- Related glossary terms:
  - [Real User Monitoring](https://developer.mozilla.org/en-US/docs/Glossary/Real%20User%20Monitoring) (RUM)
  - [Beacon](https://developer.mozilla.org/en-US/docs/Glossary/Beacon)
- [Real User Monitoring (RUM) versus Synthetic Monitoring](../web-performance/Web-Performance-Guides-Rum-vs-Synthetic--a2c989e3e5.md)
