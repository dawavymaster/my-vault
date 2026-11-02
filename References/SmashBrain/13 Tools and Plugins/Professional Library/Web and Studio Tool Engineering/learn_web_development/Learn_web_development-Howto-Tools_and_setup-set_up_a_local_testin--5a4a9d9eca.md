---
title: MDN — How do you set up a local testing server?
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0645adb5976d4e0da0f9dae218bb5db16fac1bce74d20d087542735353b60a29
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1047
---

# MDN — How do you set up a local testing server?

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Making network requests with JavaScript](Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [Django Web Framework (Python)](Learn_web_development-Extensions-Server-side-Django--05f2441f59.md) · [Setting up a Django development environment](Learn_web_development-Extensions-Server-side-Django-development_e--5ffd7536b2.md) · [Express web framework (Node.js/JavaScript)](Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md) · [Website security](Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/tools_and_setup/set_up_a_local_testing_server/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/tools_and_setup/set_up_a_local_testing_server/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

This article explains how to set up a simple local testing server on your machine, and the basics of how to use it.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        You need to first know
        <a href="Learn_web_development-Howto-Web_mechanics-How_does_the_Internet_w--7a85b15978.md"
          >how the Internet works</a
        >, and
        <a href="Learn_web_development-Howto-Web_mechanics-What_is_a_web_server--168b493f2b.md"
          >what a Web server is</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>You will learn how to set up a local testing server.</td>
    </tr>
  </tbody>
</table>

## Local files vs. remote files

Throughout most of the learning area, we tell you to just open your examples directly in a browser — this can be done by double-clicking the HTML file, dragging and dropping it into the browser window, or choosing _File_ > _Open…_ and navigating to the HTML file. There are many ways to achieve this.

If the web address path starts with `file://` followed by the path to the file on your local hard drive, a local file is being used. In contrast, if you view one of our examples hosted on GitHub (or an example on some other remote server), the web address will start with `http://` or `https://`, to show that the file has been received via HTTP.

## The problem with testing local files

Some examples won't run if you open them as local files. This can be due to a variety of reasons, the most likely being:

- **They feature asynchronous requests**. Some browsers (including Chrome) will not run async requests (see [Learn: Making network requests with JavaScript](Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md)) if you just run the example from a local file. This is because of security restrictions (for more on web security, read [Website security](Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md)).
- **They feature a server-side language**. Server-side languages (such as PHP or Python) require a special server to interpret the code and deliver the results.
- **They include other files**. Browsers commonly treat requests to load resources using the `file://` scheme as cross-origin requests.
  So if you load a local file that includes other local files, this may trigger a [CORS](../glossary/Glossary-CORS--da176def7b.md) error.

## Running a simple local HTTP server

To get around the problem of async requests, we need to test such examples by running them through a local web server.

### Using an extension in your code editor

If you only need HTML, CSS and JavaScript, and no server-side language, the easiest way may be to check for extensions in your code editor. As well as automating installation and set-up for your local HTTP server, they also integrate nicely with your code editors. Testing local files in an HTTP server may be one click away.

For VS Code, try out the following free extensions:

- [Live Preview](https://marketplace.visualstudio.com/items?itemName=ms-vscode.live-server)
- [Preview on Web Server](https://marketplace.visualstudio.com/items?itemName=yuichinukiyama.vscode-preview-server)

### Using Node.js

The Node.js [`http-server`](https://www.npmjs.com/package/http-server) module is an easy way to host HTML files in any directory.

To use the module:

1. Run the following commands to check if Node.js is already installed:

   ```bash
   node -v
   npm -v
   npx -v
   ```

2. If Node.js is not installed, you need to install it. Follow the [download instructions](https://nodejs.org/en/download) in the Node.js docs, then run the above commands again to check if the installation is successful.

3. Let's assume the directory is `/path/to/project`. Run the following command to start the server:

   ```bash
   npx http-server /path/to/project -o -p 9999
   ```

   This hosts all files in the `/path/to/project` directory on `localhost:9999`. The option `-o` will open the `index.html` page in a web browser. If `index.html` doesn't exist, then the directory is displayed instead.

### Using Python

Another way to achieve this is to use Python's `http.server` module.

> [!NOTE]
> Older versions of Python (up to version 2.7) provided a similar module named `SimpleHTTPServer`. Python 2 is already end-of-life so we recommend using Python 3.

To do this:

1. Run the following command to check if Python is already installed:

   ```bash
   python -V
   # If the above fails, try:
   python3 -V
   # Or, if the "py" command is available, try:
   py -3 -V
   ```

2. If Python is not installed, you need to install it. Follow the [download instructions](https://www.python.org/downloads/) in the Python docs (we also have more detailed explanations in our [Django tutorial](Learn_web_development-Extensions-Server-side-Django-development_e--5ffd7536b2.md)), then run the above commands again to check if the installation is successful.

3. If Python is set up, navigate to the directory that contains the website code you want to test, using the `cd` command.

   ```bash
   # include the directory name to enter it, for example
   cd Desktop
   # use two dots to jump up one directory level if you need to
   cd ..
   ```

4. Enter the command to start up the server in that directory:

   ```bash
   # On Windows, try "python -m http.server" or "py -3 -m http.server"
   python3 -m http.server
   ```

5. By default, this will run the contents of the directory on a local web server, on port 8000. You can go to this server by going to the URL `localhost:8000` in your web browser. Here you'll see the contents of the directory listed — click the HTML file you want to run.

> [!NOTE]
> If you already have something running on port 8000, you can choose another port by running the server command followed by an alternative port number, e.g., `python3 -m http.server 7800`. You can then access your content at `localhost:7800`.

## Running server-side languages locally

The best approach for working with server side languages, such as Python, PHP, or JavaScript, depends on the server-side language you are using, and whether you're working with a web framework or "stand-alone" code.

If you're working with a web framework, usually the framework will provide its own development server.
For example, the following languages/frameworks come with a development server:

- Python web frameworks, such as [Django](Learn_web_development-Extensions-Server-side-Django--05f2441f59.md), [Flask](https://flask.palletsprojects.com/), and [Pyramid](https://trypyramid.com/).
- Node/JavaScript frameworks such as [Express Web Framework (Node.js/JavaScript)](Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md)
- PHP has its own [built-in development server](https://www.php.net/manual/en/features.commandline.webserver.php):

  ```bash
  cd path/to/your/php/code
  php -S localhost:8000
  ```

If you're not working directly with a server-side framework or a programming language that provides a development server, Python's `http.server` module can also be used to test server-side code written in languages such as Python, PHP, JavaScript, and so on, by invoking server-side Common Gateway Interface (CGI) scripts.
For examples of how to use this feature see [Execute a Script Remotely Through the Common Gateway Interface (CGI)](https://realpython.com/python-http-server/#execute-a-script-remotely-through-the-common-gateway-interface-cgi) in _How to Launch an HTTP Server in One Line of Python Code_ on realpython.com.
