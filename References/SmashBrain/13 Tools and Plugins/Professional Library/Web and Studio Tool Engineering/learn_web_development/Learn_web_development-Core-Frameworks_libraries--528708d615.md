---
title: MDN — JavaScript frameworks and libraries
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e43b5e068969b23713575a98f961e2eb4024ac08fff8c22c5e374ebb7fe2255f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1204
---

# MDN — JavaScript frameworks and libraries

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to client-side frameworks](Learn_web_development-Core-Frameworks_libraries-Introduction--9a2f455b64.md) · [Framework main features](Learn_web_development-Core-Frameworks_libraries-Main_features--1cdd8c9fc0.md) · [Accessibility in React](Learn_web_development-Core-Frameworks_libraries-React_accessibili--c5d7562e1e.md) · [Componentizing our React app](Learn_web_development-Core-Frameworks_libraries-React_components--311aa3fdb5.md) · [Getting started with React](Learn_web_development-Core-Frameworks_libraries-React_getting_sta--9b87a1bf93.md) · [React interactivity: Events and state](Learn_web_development-Core-Frameworks_libraries-React_interactivi--f12bd9becc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/frameworks_libraries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/frameworks_libraries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Core/Frameworks_libraries/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries)

JavaScript frameworks are an essential part of modern front-end web development, providing developers with tried and tested tools for building scalable, interactive web applications. Many modern companies use frameworks as a standard part of their tooling, so many front-end development jobs now require framework experience. This set of articles provides a comfortable starting point to help you begin learning frameworks.

As an aspiring front-end developer, it can be hard to work out where to begin when learning frameworks — there are so many frameworks to choose from, new ones appear all the time, they mostly work in a similar way but do some things differently, and there are some specific things to be careful about when using frameworks.

We are not aiming to exhaustively teach you everything you need to know about React/ReactDOM, or any other specific framework; the framework teams' own docs (and other resources) do that job already. Instead, we want to back up and first answer more fundamental questions such as:

- Why should I use a framework? What problems do they solve for me?
- What questions should I ask when trying to choose a framework? Do I even need to use a framework?
- What features do frameworks have? How do they work in general, and how do frameworks' implementations of these features differ?
- How do they relate to "vanilla" JavaScript or HTML?

After that, we'll provide some tutorials covering the essentials of React, a popular framework choice, to provide you with enough context and familiarity to start going into greater depth yourself. We want you to go forward and learn about frameworks in a pragmatic way that doesn't forget about web platform fundamental best practices such as accessibility.

> [!NOTE]
> Scrimba's [Libraries/Frameworks](https://scrimba.com/learn-react-c0e/~033a?via=mdn) <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup> interactive tutorial provides a useful summary of frameworks versus libraries, a brief history of libraries and frameworks on the web, and some background information specifically on React.

## Prerequisites

You should really learn the basics of the core web languages first before attempting to move on to learning client-side frameworks — [HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md), [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md), and especially [JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md).

Your code will be richer and more professional as a result, and you'll be able to troubleshoot problems with more confidence if you understand the fundamental web platform features that the frameworks are building on top of.

## Introductory tutorials

- [Introduction to client-side frameworks](Learn_web_development-Core-Frameworks_libraries-Introduction--9a2f455b64.md)
  - : We begin our look at frameworks with a general overview of the area, looking at a brief history of JavaScript and frameworks, why frameworks exist and what they give us, how to start thinking about choosing a framework to learn, and what alternatives there are to client-side frameworks.
- [Framework main features](Learn_web_development-Core-Frameworks_libraries-Main_features--1cdd8c9fc0.md)
  - : Each major JavaScript framework has a different approach to updating the DOM, handling browser events, and providing an enjoyable developer experience. This article will explore the main features of "the big 4" frameworks, looking at how frameworks tend to work from a high level and the differences between them.

## React tutorials

> [!NOTE]
> React tutorials last tested in January 2023, with React/ReactDOM 18.2.0 and create-react-app 5.0.1.
>
> If you need to check your code against our version, you can find a finished version of the sample React app code in our [todo-react repository](https://github.com/mdn/todo-react). For a running live version, see <https://mdn.github.io/todo-react/>.

- [Getting started with React](Learn_web_development-Core-Frameworks_libraries-React_getting_sta--9b87a1bf93.md)
  - : In this article we will say hello to React. We'll discover a little bit of detail about its background and use cases, set up a basic React toolchain on our local computer, and create and play with a simple starter app, learning a bit about how React works in the process.
- [Beginning our React ToDo app](Learn_web_development-Core-Frameworks_libraries-React_todo_list_b--8e22952364.md)
  - : Let's say that we've been tasked with creating a proof-of-concept in React – an app that allows users to add, edit, and delete tasks they want to work on, and also mark tasks as complete without deleting them. This article will walk you through putting the basic `App` component structure and styling in place, ready for individual component definition and interactivity, which we'll add later.
- [Componentizing our React app](Learn_web_development-Core-Frameworks_libraries-React_components--311aa3fdb5.md)
  - : At this point, our app is a monolith. Before we can make it do things, we need to break it apart into manageable, descriptive components. React doesn't have any hard rules for what is and isn't a component – that's up to you! In this article, we will show you a sensible way to break our app up into components.
- [React interactivity: Events and state](Learn_web_development-Core-Frameworks_libraries-React_interactivi--f12bd9becc.md)
  - : With our component plan worked out, it's now time to start updating our app from a completely static UI to one that actually allows us to interact and change things. In this article we'll do this, digging into events and state along the way.
- [React interactivity: Editing, filtering, conditional rendering](Learn_web_development-Core-Frameworks_libraries-React_interactivi--0ec4497f34.md)
  - : As we near the end of our React journey (for now at least), we'll add the finishing touches to the main areas of functionality in our Todo list app. This includes allowing you to edit existing tasks and filtering the list of tasks between all, completed, and incomplete tasks. We'll look at conditional UI rendering along the way.
- [Accessibility in React](Learn_web_development-Core-Frameworks_libraries-React_accessibili--c5d7562e1e.md)
  - : In our final tutorial article, we'll focus on (pun intended) accessibility, including focus management in React, which can improve usability and reduce confusion for both keyboard-only and screen reader users.
- [React resources](Learn_web_development-Core-Frameworks_libraries-React_resources--f4436f4135.md)
  - : Our final article provides you with a list of React resources that you can use to go further in your learning.

## Other framework choices

If you don't want to start learning frameworks using React, then you are welcome to make another choice.

We'd recommend looking at the following as alternatives:

- [Angular](https://angular.dev/): Get started with the [Angular tutorial](https://angular.dev/tutorials/learn-angular).
- [Ember](https://emberjs.com/): Get started with the [Learning Ember.js docs](https://emberjs.com/learn/).
- [Svelte](https://svelte.dev/): Get started with the [Svelte tutorial](https://svelte.dev/tutorial/svelte/welcome-to-svelte).
- [Vue](https://vuejs.org/): Get started with the [Vue Quick Start](https://vuejs.org/guide/quick-start.html).

We want to say this upfront — we've **not** chosen the frameworks mentioned previously because we think they are the best, or because we endorse them in any way. We just think they score highly on the following criteria, which should be considered when starting to invest time in learning new software:

- They are well-supported and will be around for a while: Like with any software tool, it is good to stick with actively-developed choices that are likely to not be discontinued next week, and which will be desirable additions to your skill set when looking for a job.
- They have strong communities and good documentation: It is very important to be able to get help with learning a complex subject, especially when you are just starting out.

[MDN NextMenu — Learn_web_development/Core/Frameworks_libraries/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries)
