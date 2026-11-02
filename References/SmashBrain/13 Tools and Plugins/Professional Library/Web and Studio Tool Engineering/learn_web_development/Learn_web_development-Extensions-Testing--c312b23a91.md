---
title: MDN — Testing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3dd08372890385267a4b7564593769567cd69b8fc23ff368add0e35bb7ba687e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 579
---

# MDN — Testing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Introduction to automated testing](Learn_web_development-Extensions-Testing-Automated_testing--78f8be4e5d.md) · [Implementing feature detection](Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Handling common HTML and CSS problems](Learn_web_development-Extensions-Testing-HTML_and_CSS--86dbe4cc45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/testing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/testing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Extensions/Testing/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing)

Any codebase past a certain level of complexity needs to have a system of tests associated with it, to make sure that as new code is added, the codebase continues to function correctly and performantly, and continues to meet the users' needs. This module lists the fundamentals that you should start with.

> [!NOTE]
> This module was originally dedicated in its entirety to cross-browser testing, but we are in the process of refocusing it to cover testing in general. When we find the time, we are intending to update the material to cover General testing fundamentals, Functional and compat testing, and Usability testing.

## Prerequisites

Before starting this module, You should really have learned the fundamentals of [HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md), [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md), and [JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md).

## Tutorials

- [Introduction to cross-browser testing](Learn_web_development-Extensions-Testing-Introduction--45e4771db7.md)
  - : This article starts the module off by providing an overview of the topic of cross-browser testing, answering questions such as "what is cross-browser testing?", "what are the most common types of problems you'll encounter?", and "what are the main approaches for testing, identifying, and fixing problems?"
- [Strategies for carrying out testing](Learn_web_development-Extensions-Testing-Testing_strategies--11be678694.md)
  - : Next, we drill down into carrying out testing, looking at identifying a target audience (e.g., what browsers, devices, and other segments should you make sure are tested), lo-fi testing strategies (get yourself a range of devices and some virtual machines and do ad hoc tests when needed), higher tech strategies (automation, using dedicated testing apps), and testing with user groups.
- [Handling common HTML and CSS problems](Learn_web_development-Extensions-Testing-HTML_and_CSS--86dbe4cc45.md)
  - : With the scene set, we'll now look specifically at the common cross-browser problems you will come across in HTML and CSS code, and what tools can be used to prevent problems from happening, or fix problems that occur. This includes linting code, handling CSS prefixes, using browser dev tools to track down problems, using polyfills to add support into browsers, tackling responsive design problems, and more.
- [Implementing feature detection](Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md)
  - : Feature detection involves working out whether a browser supports a certain block of code, and running different code dependent on whether it does (or doesn't), so that the browser can always provide a working experience rather than crashing/erroring in some browsers. This article details how to write your own simple feature detection, how to use a library to speed up implementation, and native features for feature detection such as `@supports`.
- [Introduction to automated testing](Learn_web_development-Extensions-Testing-Automated_testing--78f8be4e5d.md)
  - : Manually running tests on several browsers and devices, several times per day, can get tedious and time-consuming. To handle this efficiently, you should become familiar with automation tools. In this article, we look at what is available, how to use task runners, and the basics of how to use commercial browser test automation apps such as Sauce Labs and Browser Stack.
- [Setting up your own test automation environment](Learn_web_development-Extensions-Testing-Your_own_automation_envi--8ff2380d2a.md)
  - : In this article, we will teach you how to install your own automation environment and run your own tests using Selenium/WebDriver and a testing library such as selenium-webdriver for Node. We will also look at how to integrate your local testing environment with commercial apps like the ones discussed in the previous article.

[MDN NextMenu — Learn_web_development/Extensions/Testing/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing)
