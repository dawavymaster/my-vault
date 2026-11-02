---
title: MDN — console
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/console
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7eb33c41f8861926d1617c7b53532207fe69cfbbea37b45b70f831dca49712c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1436
---

# MDN — console

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) · [Window: structuredClone() method](Web-API-Window-structuredClone--2aa816b89e.md) · [console: assert() static method](Web-API-console-assert_static--977cf8b301.md) · [console: debug() static method](Web-API-console-debug_static--489ffba8a2.md) · [console: dir() static method](Web-API-console-dir_static--fa8def15ca.md) · [console: error() static method](Web-API-console-error_static--3cb0cf764e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/console) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.console`

## Reference text

*[worker availability: see upstream page]*

The **`console`** object provides access to the debugging console (e.g., the [Web console](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html) in Firefox).

Implementations of the console API may differ between runtimes. In particular, some console methods may work differently or not work at all in some online editors and IDEs. To see the behavior described in this documentation, try the methods in your browser's developer tools, although even here, there are some differences between browsers.

The `console` object is available in any global scope. For example:

```js
console.log("Failed to open the specified link");
```

## Instance methods

- [console.assert()](Web-API-console-assert_static--977cf8b301.md)
  - : Log an error message to console if the first argument is `false`.
- [console.clear()](https://developer.mozilla.org/en-US/docs/Web/API/console/clear_static)
  - : Clear the console.
- [console.context()](https://developer.mozilla.org/en-US/docs/Web/API/console/context_static) [Upstream template: Non-standard_inline]
  - : Creates a new console context, an object with most of the `console` methods whose messages are associated with an optional label.
- [console.count()](https://developer.mozilla.org/en-US/docs/Web/API/console/count_static)
  - : Log the number of times this line has been called with the given label.
- [console.countReset()](https://developer.mozilla.org/en-US/docs/Web/API/console/countReset_static)
  - : Resets the value of the counter with the given label.
- [console.debug()](Web-API-console-debug_static--489ffba8a2.md)
  - : Outputs a message to the console with the debug log level.
- [console.dir()](Web-API-console-dir_static--fa8def15ca.md)
  - : Displays an interactive listing of the properties of a specified JavaScript object. This listing lets you use disclosure triangles to examine the contents of child objects.
- [console.dirxml()](https://developer.mozilla.org/en-US/docs/Web/API/console/dirxml_static)
  - : Displays an XML/HTML Element representation of the specified object if possible or the JavaScript Object view if it is not possible.
- [console.error()](Web-API-console-error_static--3cb0cf764e.md)
  - : Outputs a message to the console with the error log level.
- `console.exception()` [Upstream template: Non-standard_inline] *[deprecated]*
  - : An alias for `console.error()`.
- [console.group()](Web-API-console-group_static--948edcff68.md)
  - : Creates a new inline [group](#using_groups_in_the_console), indenting all following output by another level. To move back out a level, call `console.groupEnd()`.
- [console.groupCollapsed()](https://developer.mozilla.org/en-US/docs/Web/API/console/groupCollapsed_static)
  - : Creates a new inline [group](#using_groups_in_the_console), indenting all following output by another level. However, unlike `console.group()` this starts with the inline group collapsed requiring the use of a disclosure button to expand it. To move back out a level, call `console.groupEnd()`.
- [console.groupEnd()](https://developer.mozilla.org/en-US/docs/Web/API/console/groupEnd_static)
  - : Exits the current inline [group](#using_groups_in_the_console).
- [console.info()](Web-API-console-info_static--00bbe7ac0d.md)
  - : Outputs a message to the console with the info log level.
- [console.log()](Web-API-console-log_static--e8f16ac90e.md)
  - : Outputs a message to the console.
- [console.profile()](https://developer.mozilla.org/en-US/docs/Web/API/console/profile_static) [Upstream template: Non-standard_inline]
  - : Starts the browser's built-in profiler (for example, the [Firefox performance tool](https://firefox-source-docs.mozilla.org/devtools-user/performance/index.html)). You can specify an optional name for the profile.
- [console.profileEnd()](https://developer.mozilla.org/en-US/docs/Web/API/console/profileEnd_static) [Upstream template: Non-standard_inline]
  - : Stops the profiler. You can see the resulting profile in the browser's performance tool (for example, the [Firefox performance tool](https://firefox-source-docs.mozilla.org/devtools-user/performance/index.html)).
- [console.table()](Web-API-console-table_static--678af5b136.md)
  - : Displays tabular data as a table.
- [console.time()](Web-API-console-time_static--de95e43e10.md)
  - : Starts a [timer](#timers) with a name specified as an input parameter. Up to 10,000 simultaneous timers can run on a given page.
- [console.timeEnd()](Web-API-console-timeEnd_static--80a7839e20.md)
  - : Stops the specified [timer](#timers) and logs the elapsed time in milliseconds since it started.
- [console.timeLog()](Web-API-console-timeLog_static--3b10586ba0.md)
  - : Logs the value of the specified [timer](#timers) to the console.
- [console.timeStamp()](https://developer.mozilla.org/en-US/docs/Web/API/console/timeStamp_static) [Upstream template: Non-standard_inline]
  - : Adds a marker to a performance recording in developer tools that support it. Recording and display depend on the browser and profiling tool.
- [console.trace()](https://developer.mozilla.org/en-US/docs/Web/API/console/trace_static)
  - : Outputs a [stack trace](#stack_traces).
- [console.warn()](Web-API-console-warn_static--55fc79a209.md)
  - : Outputs a message to the console with the warning log level.

## Examples

### Outputting text to the console

The console's most frequently used feature is logging text and other data. There are several categories of output you can generate using the [console.log()](Web-API-console-log_static--e8f16ac90e.md), [console.info()](Web-API-console-info_static--00bbe7ac0d.md), [console.warn()](Web-API-console-warn_static--55fc79a209.md), [console.error()](Web-API-console-error_static--3cb0cf764e.md), or [console.debug()](Web-API-console-debug_static--489ffba8a2.md) methods. Each of these results in output styled differently in the log, and you can use the filtering controls provided by your browser to view only the kinds of output that interest you.

There are two ways to use each of the output methods:

- Pass in a variable number of arguments whose string representations get concatenated into one string, then output to the console.
- Pass in a string containing zero or more substitution strings followed by a variable number of arguments to replace them.

#### Outputting a single object

The simplest way to use the logging methods is to output a single object:

```js
const someObject = { str: "Some text", id: 5 };
console.log(someObject);
```

The output looks something like this:

```plain
{str:"Some text", id:5}
```

The browser will display as much information about the object as it can and wishes to. For example, private state of the object may be displayed too. Certain types of objects, such as DOM elements or functions, may also be displayed in a special way.

#### Snapshotting objects

Information about an object is lazily retrieved. This means that the log message shows the content of an object at the time when it's first viewed, not when it was logged. For example:

```js
const obj = {};
console.log(obj);
obj.prop = 123;
```

This will output `{}`. However, if you expand the object's details, you will see `prop: 123`.

If you are going to mutate your object and you want to prevent the logged information from being updated, you can [deep-clone](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) the object before logging it. A common way is to [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) and then [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) it:

```js
console.log(JSON.parse(JSON.stringify(obj)));
```

There are other alternatives that work in browsers, such as [structuredClone()](Web-API-Window-structuredClone--2aa816b89e.md), which are more effective at cloning different types of objects.

#### Outputting multiple objects

You can also output multiple objects by listing them when calling the logging method, like this:

```js
const car = "Dodge Charger";
const someObject = { str: "Some text", id: 5 };
console.info("My first car was a", car, ". The object is:", someObject);
```

The output will look like this:

```plain
My first car was a Dodge Charger . The object is: {str:"Some text", id:5}
```

#### Using string substitutions

The first parameter to the logging methods can be a string containing zero or more substitution strings. Each substitution string is replaced by the corresponding argument value.

- `%o`
  - : Outputs a JavaScript object in the "optimally useful formatting" style, for example DOM elements may be displayed the same way as they would appear in the element inspector.
- `%O`
  - : Outputs a JavaScript object in the "generic JavaScript object formatting" style, usually in the form of an expandable tree. This is similar to [console.dir()](Web-API-console-dir_static--fa8def15ca.md).
- `%d` or `%i`
  - : Outputs an integer.
- `%s`
  - : Outputs a string.
- `%f`
  - : Outputs a floating-point value.
- `%c`
  - : Applies CSS style rules to all following text. See [Styling console output](#styling_console_output).

Some browsers may implement additional format specifiers. For example, Safari and Firefox support the C-style precision formatting `%.<precision>f`. For example `console.log("Foo %.2f", 1.1)` will output the number to 2 decimal places: `Foo 1.10`, while `console.log("Foo %.2d", 1.1)` will output the number as two significant figures with a leading 0: `Foo 01`.

Each of these pulls the next argument after the format string off the parameter list. For example:

```js
for (let i = 0; i < 5; i++) {
  console.log("Hello, %s. You've called me %d times.", "Bob", i + 1);
}
```

The output looks like this:

```plain
Hello, Bob. You've called me 1 times.
Hello, Bob. You've called me 2 times.
Hello, Bob. You've called me 3 times.
Hello, Bob. You've called me 4 times.
Hello, Bob. You've called me 5 times.
```

#### Styling console output

You can use the `%c` directive to apply a CSS style to console output:

```js
console.log(
  "This is %cMy stylish message",
  "color: yellow; font-style: italic; background-color: blue;padding: 2px",
);
```

The text before the directive will not be affected, but the text after the directive will be styled using the CSS declarations in the parameter.

[Source image: Styled Text in Firefox console](https://developer.mozilla.org/en-US/docs/Web/API/console/css-styling.png)

You may use `%c` multiple times:

<!-- cSpell:ignore corange cred -->

```js
console.log(
  "Multiple styles: %cred %corange",
  "color: red",
  "color: orange",
  "Additional unformatted message",
);
```

The properties usable along with the `%c` syntax are as follows (at least, in Firefox — they may differ in other browsers):

- [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) and its longhand equivalents
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) and its longhand equivalents
- [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)
- [box-decoration-break](../web-css/Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md)
- [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [clear](../web-css/Web-CSS-Reference-Properties-clear--b7cab5a4e5.md) and [float](../web-css/Web-CSS-Reference-Properties-float--aff2662e61.md)
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [cursor](../web-css/Web-CSS-Reference-Properties-cursor--b04630c553.md)
- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) and its longhand equivalents
- [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
- [outline](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md) and its longhand equivalents
- [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md)
- `text-*` properties such as [text-transform](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md)
- [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
- [word-spacing](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md) and [word-break](../web-css/Web-CSS-Reference-Properties-word-break--45e6101ba1.md)
- [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> [!NOTE]
> Each console message behaves like an inline element by default. If you want properties such as `padding`, `margin`, and so on to have any effect, you can set the `display` property to `display: inline-block`.

> [!NOTE]
> In order to support both light and dark color schemes, [color_value/light-dark](../web-css/Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md) can be used when specifying colors; for example: `color: light-dark(#D00000, #FF4040);`

### Using groups in the console

You can use nested groups to help organize your output by visually combining related material. To create a new nested block, call `console.group()`. The `console.groupCollapsed()` method is similar but creates the new block collapsed, requiring the use of a disclosure button to open it for reading.

To exit the current group, call `console.groupEnd()`. For example, given this code:

```js
console.log("This is the outer level");
console.group("First group");
console.log("In the first group");
console.group("Second group");
console.log("In the second group");
console.warn("Still in the second group");
console.groupEnd();
console.log("Back to the first group");
console.groupEnd();
console.debug("Back to the outer level");
```

The output looks like this:

[Source image: Demo of nested groups in Firefox console](https://developer.mozilla.org/en-US/docs/Web/API/console/console_groups_demo.png)

### Timers

You can start a timer to calculate the duration of a specific operation. To start one, call the `console.time()` method, giving it a name as the only parameter. To stop the timer, and to get the elapsed time in milliseconds, just call the `console.timeEnd()` method, again passing the timer's name as the parameter. Up to 10,000 timers can run simultaneously on a given page.

For example, given this code:

```js
console.time("answer time");
alert("Click to continue");
console.timeLog("answer time");
alert("Do a bunch of other stuff…");
console.timeEnd("answer time");
```

Will log the time needed by the user to dismiss the alert box, log the time to the console, wait for the user to dismiss the second alert, and then log the ending time to the console:

[Source image: Time log in Firefox console](https://developer.mozilla.org/en-US/docs/Web/API/console/console-timelog.png)

Notice that the timer's name is displayed both when the timer is started and when it's stopped.

### Stack traces

The console object also supports outputting a stack trace; this will show you the call path taken to reach the point at which you call [console.trace()](https://developer.mozilla.org/en-US/docs/Web/API/console/trace_static). Given code like this:

```js
function foo() {
  function bar() {
    console.trace();
  }
  bar();
}

foo();
```

The output in the console looks something like this:

[Source image: Stack trace in Firefox console](https://developer.mozilla.org/en-US/docs/Web/API/console/api-trace2.png)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console)

## See also

- [Firefox Developer Tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html)
- [Web console](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html) — how the Web console in Firefox handles console API calls
- [about:debugging](https://firefox-source-docs.mozilla.org/devtools-user/about_colon_debugging/index.html) — how to see console output when the debugging target is a mobile device
- [Google Chrome DevTools](https://developer.chrome.com/docs/devtools/console/api/)
- [Microsoft Edge DevTools](https://learn.microsoft.com/en-us/archive/microsoft-edge/legacy/developer/)
- [Safari Web Inspector](https://developer.apple.com/library/archive/documentation/AppleApplications/Conceptual/Safari_Developer_Guide/Console/Console.html)
