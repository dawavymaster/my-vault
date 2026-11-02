---
title: MDN — Web performance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0009e7ebb121e387d432ae7394139dd4e2185aca856635dfcaa71277f3eba20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1005
---

# MDN — Web performance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility on the web](Learn_web_development-Core-Accessibility--7907b908f5.md) · [Responsive web design](Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Web Performance best practices & tips](Learn_web_development-Extensions-Performance-Best_practices--d80aff1ede.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Extensions/Performance/why_web_performance](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance)

Building websites requires HTML, CSS, and JavaScript. To build websites and applications people want to use, which attract and retain users, you need to create a good user experience. Part of good user experience is ensuring the content is quick to load and responsive to user interaction. This is known as **web performance**, and in this module you'll focus on the fundamentals of how to create performant websites.

The rest of our beginner's learning material tries to stick to web best practices such as performance and [accessibility](Learn_web_development-Core-Accessibility--7907b908f5.md) as much as possible, however, it is good to focus specifically on such topics too, and make sure you are familiar with them.

## Prerequisites

While knowing HTML, CSS, and JavaScript is needed for implementing many web performance improvement recommendations, knowing how to build applications is not a necessary prerequisite for understanding and measuring web performance. We do however recommend that before you work through this module, you at least get a basic idea of web development by working through our [Your first website](Learn_web_development-Getting_started-Your_first_website--6f77292e46.md) module.

It would also be helpful to go a bit deeper into these topics, with modules such as:

- [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md)
- [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md)
- [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md)

## Guides

- [The "why" of web performance](Learn_web_development-Extensions-Performance-why_web_performance--fae0a4ec6d.md)
  - : This article discusses why web performance is important for accessibility, user experience and your business goals.
- [What is web performance?](Learn_web_development-Extensions-Performance-What_is_web_performa--0d1882c9c5.md)
  - : You know web performance is important, but what constitutes web performance? This article introduces the components of performance, from web page loading and rendering, including how your content makes it into your users' browser to be viewed, to what groups of people we need to consider when thinking about performance.
- [How do users perceive performance?](Learn_web_development-Extensions-Performance-Perceived_performanc--3190a89e37.md)
  - : More important than how fast your website is in milliseconds, is how fast your users perceive your site to be. These perceptions are impacted by actual page load time, idling, responsiveness to user interaction, and the smoothness of scrolling and other animations. In this article, we discuss the various loading metrics, animation, and responsiveness metrics, along with best practices to improve user perception, if not the actual timings.
- [Measuring performance](Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md)
  - : Now that you understand a few performance metrics, we take a deeper dive into performance tools, metrics, and APIs and how we can make performance part of the web development workflow.
- [Multimedia: images](Learn_web_development-Extensions-Performance-Multimedia--39138e06e3.md)
  - : The lowest hanging fruit of web performance is often media optimization. Serving different media files based on each user agent's capability, size, and pixel density is possible. In this article we discuss the impact images have on performance, and the methods to reduce the number of bytes sent per image.
- [Multimedia: video](Learn_web_development-Extensions-Performance-video--23b8bdcc44.md)
  - : The lowest hanging fruit of web performance is often media optimization. In this article we discuss the impact video content has on performance, and cover tips like removing audio tracks from background videos can improve performance.
- [JavaScript performance optimization](Learn_web_development-Extensions-Performance-JavaScript--d8805d12cc.md)
  - : JavaScript, when used properly, can allow for interactive and immersive web experiences — or it can significantly harm download time, render time, in-app performance, battery life, and user experience. This article outlines some JavaScript best practices that should be considered to ensure even complex content is as performant as possible.
- [HTML performance optimization](Learn_web_development-Extensions-Performance-HTML--a0536fdfbc.md)
  - : Some attributes and the source order of your markup can impact the performance or your website. By minimizing the number of DOM nodes, making sure the best order and attributes are used for including content such as styles, scripts, media, and third-party scripts, you can drastically improve the user experience. This article looks in detail at how HTML can be used to ensure maximum performance.
- [CSS performance optimization](Learn_web_development-Extensions-Performance-CSS--03b038e299.md)
  - : CSS may be a less important optimization focus for improved performance, but there are some CSS features that impact performance more than others. In this article we look at some CSS properties that impact performance and suggested ways of handling styles to ensure performance is not negatively impacted.
- [The business case for web performance](Learn_web_development-Extensions-Performance-business_case_for_pe--e825f3bc28.md)
  - : There are many things a developer can do to improve performance, but how fast is fast enough? How can you convince powers that be of the importance of these efforts? Once optimized, how can you ensure bloat doesn't come back? In this article we look at convincing management, developing a performance culture and performance budget, and introduce ways to ensure regressions don't sneak into your code base.
- [Web Performance best practices & tips](Learn_web_development-Extensions-Performance-Best_practices--d80aff1ede.md)
  - : This article covers several topics at a basic level and provides links to deeper dives to improve performance for each topic. In addition to front-end topics such as HTML, CSS, JavaScript, and media files, it also covers APIs, developer tools, best practices, and bad practices relating to web performance.

## See also

- [Responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
  - : In this article, we'll learn about the concept of responsive images — images that work well on devices with widely differing screen sizes, resolutions, and other such features — and look at what tools HTML provides to help implement them. This helps to improve performance across different devices. Responsive images are just one part of [responsive design](Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md), a future CSS topic for you to learn.
- [Main web performance section on MDN](../web-performance/Web-Performance--52fd4fa095.md)
  - : Our main web performance section — here you'll find much more detail on web performance including overviews of performance APIs, testing and analysis tools, and performance bottleneck gotchas.

[MDN NextMenu — Learn_web_development/Extensions/Performance/why_web_performance](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance)
