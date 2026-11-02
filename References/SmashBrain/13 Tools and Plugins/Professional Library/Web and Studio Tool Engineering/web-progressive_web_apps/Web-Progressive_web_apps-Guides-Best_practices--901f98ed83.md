---
title: MDN — Best practices for PWAs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Best_practices
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64c4f463f53b3daf548a87bf05c9372630fc908e043b2b7b625a66a85ff6afcb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1272
---

# MDN — Best practices for PWAs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Semantics](../glossary/Glossary-Semantics--70821ccdb8.md) · [Responsive web design](../learn_web_development/Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md) · [Testing](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Notifications API](../web-api/Web-API-Notifications_API--7b644fc534.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Best_practices) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/guides/best_practices/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/guides/best_practices/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[Progressive Web Apps](Web-Progressive_web_apps--84dda2bff7.md) (PWAs) can be installed on devices and used as traditional websites in web browsers. This means that PWAs need to be able to adapt to different environments and to different user expectations.

This article provides a list of best practices to help you make sure your PWA is as good as it can be.

## Adapt to all browsers

Your PWA is based on Web technologies. This means that, on top of being installable on devices, PWAs can run in web browsers too. To ensure compatibility, it's essential to [test your app](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md) across various browsers and operating systems.

Consider the diverse range of browsers your users may use and cater to a wide spectrum of potential users. Using [feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) allows you to deliver a usable experience to the broadest audience.

Feature detection also helps with [Progressive Enhancement](https://developer.mozilla.org/en-US/docs/Glossary/Progressive%20Enhancement), a design philosophy that makes it possible to deliver a great experience to as many users as possible.

With Progressive Enhancement, you focus on making the core functionalities of your app work universally first by using the simplest technology, then enhancing the experience for supporting devices.

For example, handling form submissions with the HTML [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element means that the form will work on all browsers, including those that don't support JavaScript. You can then progressively enhance the form by adding client-side validation and JavaScript-based submission handling for a better experience on compatible devices.

## Adapt to all devices

Similar to how testing your app across various browsers is important, testing across devices ensures your app is accessible to the broadest audience.

[Responsive design](../learn_web_development/Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md) is crucial for PWAs to ensure the content is accessible on any screen size. Users should be able to access all features and content regardless of their device's screen size. By rearranging content at different viewport sizes, you can prioritize important data and actions.

Ensure users can interact with your application no matter how they access your content. Support keyboard and mouse, as well as touch or stylus input methods. Make sure all your application features can be accessed through any input method.

Finally, use [semantic HTML elements](../glossary/Glossary-Semantics--70821ccdb8.md) rather than recreating your own buttons or form elements as semantic HTML elements support all user input methods right out of the box.

## Provide an offline experience

Users of installed apps expect them to always work; even when connected to a slow or unreliable network or when their device is completely offline.

### Custom offline page

At the very least, your PWA should provide a custom offline page that informs the user that they are offline instead of showing the generic browser error page. A custom offline page provides a more consistent experience across browsers and devices and keeps the user engaged with your app.

You can provide a custom offline page by using a [service worker](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) to intercept network requests and respond with the custom offline page when the user is offline.

### Offline operation

To go further and provide an app-like experience, your PWA should function when the user is offline. This means that the user can continue using some, and preferably all, of your app's functionality even when they are offline.

Consider the following scenario: the user composes a long email and presses "Send", not realizing they have lost network connectivity. Because your app works offline, the email will be saved locally and sent automatically when the device is back online.

Learn more about [offline and background operations](Web-Progressive_web_apps-Guides-Offline_and_background_operation--e19b49ff29.md).

## Support deep links

Deep links are hyperlinks that point to specific pages within your app's domain. For example, your app's home page might be available at `https://example.com/`, but you can also link to a specific product page at `https://example.com/products/123`.

The ability to refer to any resource by a unique URL is one of the most powerful features of the web. Because they're built on web technologies, PWAs can, and should, take advantage of this feature.

Making different sections of your app available via unique URLs allows users to bookmark, navigate directly to, and share specific content within your app. It also allows search engines to index your app's content and make it discoverable through web searches.

## Make it fast

Users have different expectations for installed apps than they do for websites. Users anticipate websites to need time for loading and navigation, particularly on poor network connections. However, they expect installed apps to be always fast and responsive.

The speed at which your app loads and performs its core functions plays a key role in user engagement and retention. The longer it takes for your app to respond, the more users will abandon it.

There are tools, APIs, and best practices that help measure and improve performance. To learn more, see [web performance](../web-performance/Web-Performance--52fd4fa095.md).

## Make it accessible

Accessibility is crucial to ensure everyone can use your app, regardless of an individual's abilities or the device they use to access your app. Accessibility ensures that as many people can use your app as possible. Accessibility is also required by law. Furthermore, accessibility often leads to better user experience for everyone, not just those with permanent or temporary disabilities.

Learn how to make your app accessible in [accessibility](../web-accessibility/Web-Accessibility--6f26081573.md).

## Provide an app-like experience

### Integrate with the operating system

Users expect installed PWAs to behave like any installed platform-specific app. To provide the app-like experience that users expect, integrate your app with the operating system in some way. For example:

- Use the [Notifications API](../web-api/Web-API-Notifications_API--7b644fc534.md) to send notifications to the user's device.
- Handle files with the [`file_handlers`](Web-Progressive_web_apps-Manifest-Reference-file_handlers--ceac346943.md) web app manifest member.
- [Display badges](Web-Progressive_web_apps-How_to-Display_badge_on_app_icon--4f28203282.md) on the app icon.
- Enable [data sharing between apps](Web-Progressive_web_apps-How_to-Share_data_between_apps--a27aa85a75.md).

Many of the [web app manifest members](Web-Progressive_web_apps-Manifest--65949041a0.md) can be used to customize the way your app is displayed on the user's device and integrate more deeply within the operating system.

### App look and feel

Users install apps to get a more focused experience than what they get from websites and achieve tasks more efficiently. They expect apps to be more streamlined, with less clutter, and to focus on the most important tasks.

Make sure your PWA provides an app-like experience by considering the following guidelines:

- Use a [standalone display mode](Web-Progressive_web_apps-How_to-Create_a_standalone_app--8591e68d16.md) to give your app its own dedicated window.
- [Define your app icon](Web-Progressive_web_apps-How_to-Define_app_icons--575e88eca7.md).
- Detect the user's preferred theme with the [prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media feature and adapt your app's theme accordingly.
- [Customize your app's theme and background colors](Web-Progressive_web_apps-How_to-Customize_your_app_colors--331abb029c.md) to provide a more polished experience that feels more like a platform-specific app.
- De-clutter the content and focus on the most important tasks that your app lets users achieve. This may mean removing big headers and footers that are traditionally found on websites and replacing them with a menu metaphor instead.
- Use the `system-ui` [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) to make your content feel more platform-native and load faster without requiring users to download a custom font.

## See also

- [What makes a good Progressive Web App](https://web.dev/articles/pwa-checklist) on web.dev (2022).
- [Best practices for PWAs](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/best-practices) on learn.microsoft.com (2023).
