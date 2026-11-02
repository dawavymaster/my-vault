---
title: MDN — Version control
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Version_control
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2502139fef8d2fd4309ccb887c94facf1ac15d5cde8a64a57f4e69ffe81ade9b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 581
---

# MDN — Version control

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Command line crash course](Learn_web_development-Getting_started-Environment_setup-Command_l--916fadf8ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Version_control) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/version_control/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/version_control/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN PreviousMenu — Learn_web_development/Core/Design_for_developers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Version_control)

Version control tools (often called **Version Control Systems** or **VCS**) are an essential part of modern coding workflows–for backing up code, collaborating on codebases, and rolling back to earlier versions if required.

[Git](https://git-scm.com/) is an example of a version control tool. [GitHub](https://github.com/), on the other hand, is a website and infrastructure that provides a Git server plus a number of useful tools for working with Git repositories, both individually and in teams. GitHub lets you report issues with the code, review code collaboratively, and offers project management features such as triaging issues, assigning tasks, planning projects, and more.

This module takes you through the essentials of version control using Git and GitHub.

## Prerequisites

- A desktop computer with Git installed on it (see the [Git downloads page](https://git-scm.com/downloads/)).
- A tool to use Git. Depending on how you like to work, you could use:
  - A [Git GUI client](https://git-scm.com/downloads/guis/) (we'd recommend [GitHub Desktop](https://desktop.github.com/download/), [SourceTree](https://www.sourcetreeapp.com/) or [Git Kraken](https://gitkraken.com/)).
  - A command line/terminal window (check out our [Command line crash course](Learn_web_development-Getting_started-Environment_setup-Command_l--916fadf8ae.md) for an introduction).
- A [GitHub account](https://github.com/signup). If you haven't already got one, sign up now using the provided link.

## Guides

- [What is GitHub? (from GitHub)](https://docs.github.com/en/get-started/start-your-journey/what-is-github)
  - : This covers what Git and GitHub are, how they work together, and how to get started.
- [Hello, World (from GitHub)](https://docs.github.com/en/get-started/using-github/hello-world)
  - : This practical guide jumps right into using GitHub, teaching the basics of Git such as creating repositories and branches, making commits, and opening and merging pull requests.
- [Using Git (from GitHub)](https://docs.github.com/en/get-started/using-git)
  - : The Git Handbook goes into a little more depth, explaining what a version control tool is, what a repository is, how the basic GitHub model works, Git commands and examples, and more.
- [Contributing to a project (from GitHub)](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)
  - : Forking projects is essential when you want to contribute to someone else's code. This guide explains how.
- [About Pull Requests (from GitHub)](https://docs.github.com/en/pull-requests/reference/pull-requests)
  - : A useful guide to managing pull requests. These requests are how you propose code changes to someone else's repository so they can review and potentially merge them into the main codebase.
- [About issues (from GitHub)](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues)
  - : Issues are like a forum for your GitHub project, where people can ask questions and report problems, and you can manage updates (for example assigning people to fix issues, clarifying the issue, letting people know things are fixed). This article tells you what you need to know about issues.

> [!NOTE]
> As you get deeper into Git, you'll start to realize that it is easy to go wrong when you start using more complicated commands. Don't worry, even professional web developers find Git confusing sometimes, and often solve problems by searching for solutions on the web, or consulting sites like [Flight rules for Git](https://github.com/k88hudson/git-flight-rules) and [Dangit, git!](https://dangitgit.com/).

> [!NOTE]
> Scrimba's [Intro to Git](https://scrimba.com/intro-to-git-c0l4grs2sa) <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup> provides a practical introduction to using Git and GitHub.

## See also

- Other useful topics covered in GitHub Docs include:
  - [Understanding the GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
  - [Addressing merge conflicts](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests)
  - [Ignoring files with .gitignore](https://docs.github.com/en/get-started/git-basics/ignoring-files)
  - [Authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)
  - [Mastering markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) (the text format you write in on PR, issue comments, and `.md` files).
  - [Getting Started with GitHub Pages](https://docs.github.com/en/pages/quickstart) (how to publish demos and websites on GitHub).
- [Git command list](https://git-scm.com/docs)
- [Learn Git branching](https://learngitbranching.js.org/)
- [Flight rules for Git](https://github.com/k88hudson/git-flight-rules) (a very useful compendium of ways to achieve specific things in Git, including how to correct things when you went wrong).
- [Dangit, git!](https://dangitgit.com/) (another useful compendium, specifically of ways to correct things when you went wrong).

[MDN PreviousMenu — Learn_web_development/Core/Design_for_developers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Version_control)
