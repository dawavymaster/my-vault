---
title: MDN — Server-side website programming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ac7f74bd26ef6944d1bd1682c4806a0599010c1d3c8c55b850b0819d5ed407a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 731
---

# MDN — Server-side website programming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Apache Configuration: .htaccess](Learn_web_development-Extensions-Server-side-Apache_Configuration--f8b3a95cf1.md) · [Properly configuring server MIME types](Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md) · [Django Web Framework (Python)](Learn_web_development-Extensions-Server-side-Django--05f2441f59.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-topic`

## Reference text

The **_Dynamic Websites_** – **Server-side programming** topic is a series of modules that show how to create dynamic websites; websites that deliver customized information in response to HTTP requests. The modules provide a general introduction to server-side programming, along with specific beginner-level tutorials on how to use the Django (Python) and Express (Node.js/JavaScript) web frameworks to create basic applications.

Most major websites use some kind of server-side technology to dynamically display data as required. For example, imagine how many products are available on Amazon, and imagine how many posts have been written on Facebook. Displaying all of these using different static pages would be extremely inefficient, so instead such sites display static templates (built using [HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md), [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md), and [JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md)), and then dynamically update the data displayed inside those templates when needed, such as when you want to view a different product on Amazon.

In the modern world of web development, learning about server-side development is highly recommended.

## Prerequisites

Getting started with server-side programming is usually easier than client-side development, because dynamic websites tend to perform a lot of very similar operations (retrieving data from a database and displaying it in a page, validating user-entered data and saving it in a database, checking user permissions and logging users in, etc.), and are constructed using web frameworks that make these and other common web server operations easy.

Basic knowledge of programming concepts (or of a particular programming language) is useful, but not essential. Similarly, expertise in client-side coding is not required, but a basic knowledge will help you work better with the developers creating your client-side web "front end".

You will need to understand "how the web works". We recommend that you first read the following topics:

- [What is a web server](Learn_web_development-Howto-Web_mechanics-What_is_a_web_server--168b493f2b.md)
- [What software do I need to build a website?](Learn_web_development-Howto-Tools_and_setup-What_software_do_I_ne--b19f54da52.md)
- [How do you upload files to a web server?](Learn_web_development-Howto-Tools_and_setup-Upload_files_to_a_web--a72b07b802.md)

With that basic understanding, you'll be ready to work your way through the modules in this section.

## Modules

This topic contains the following modules. You should start with the first module, then go on to one of the following modules, which show how to work with two very popular server-side languages using appropriate web frameworks.

- [Server-side website programming first steps](Learn_web_development-Extensions-Server-side-First_steps--5dc18ad969.md)
  - : This module provides technology-agnostic information about server-side website programming such as "what is it?", "how does it differ from client-side programming?", and "why is it useful?". This module also outlines some of the more popular server-side web frameworks and gives guidance on how to select the best one for your site. Lastly, an introduction to web server security is provided.
- [Django Web Framework (Python)](Learn_web_development-Extensions-Server-side-Django--05f2441f59.md)
  - : Django is an extremely popular and fully featured server-side web framework, written in Python. The module explains why Django is such a good web server framework, how to set up a development environment and how to perform common tasks with it.
- [Express Web Framework (Node.js/JavaScript)](Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md)
  - : Express is a popular web framework, written in JavaScript and hosted within the Node.js runtime environment. The module explains some of the key benefits of this framework, how to set up your development environment and how to perform common web development and deployment tasks.

## See also

- [Node server without framework](Learn_web_development-Extensions-Server-side-Node_server_without_--345df72a4d.md)
  - : This article provides a simple static file server built with pure Node.js, for those of you not wanting to use a framework.
- [Properly configuring server MIME types](Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md)
  - : Configuring your server to send the correct [MIME types](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) (also known as media types or content types) to browsers is important for browsers to be able to properly process and display the content.
    It is also important to prevent malicious content from masquerading as benign content.
- [Apache Configuration: .htaccess](Learn_web_development-Extensions-Server-side-Apache_Configuration--f8b3a95cf1.md)
  - : Apache .htaccess files allow users to configure directories of the web server they control without modifying the main configuration file.
