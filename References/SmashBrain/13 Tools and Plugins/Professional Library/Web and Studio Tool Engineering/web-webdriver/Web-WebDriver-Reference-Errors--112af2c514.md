---
title: MDN — WebDriver errors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2d0e5aef06cd1bda190b139fbbda1f5af4e156f97d8a2bd649d44df1ca7a3fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1151
---

# MDN — WebDriver errors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HTTP response status codes](../web-http/Web-HTTP-Reference-Status--c471266999.md) · [WebDriver capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Any WebDriver classic [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands) that is sent might plausibly receive an error response. An error is represented by an [HTTP response](../web-http/Web-HTTP--b32a60486b.md) with an [HTTP status code](../web-http/Web-HTTP-Reference-Status--c471266999.md) in the 4xx or 5xx range, and a JSON payload holding details of the error.

## Payload

The **error object** is a JSON Object that bears three, and sometimes four, fields:

- `error`
  - : Error type.
- `message`
  - : Human-readable description of the nature of the error.
- `stacktrace`
  - : Stacktrace report of the active stack frames at the time when the error occurred.
- `data` (optional)
  - : Arbitrary and implementation-defined data that it can be useful to present the user with.
    Many drivers include the [user prompt](../web-api/Web-API-Window-alert--b0356be752.md)'s text when encountering an [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen) error.

## Example

For example a [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request to `/session/1234/url`, where `1234` is a bogus session, would return a response with the [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found) status and the following body:

```json
{
  "value": {
    "error": "invalid session id",
    "message": "No active session with ID 1234",
    "stacktrace": ""
  }
}
```

It is optional for the driver to annotate errors with additional error data. Notably, this is common when a user prompt, such as `window.alert`, has opened a modal dialog after execution of your previous WebDriver command request.

Because both WebDriver and JavaScript execution is halted by such a dialog, we see an [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen) error in the subsequent response:

```json
{
  "value": {
    "error": "unexpected alert open",
    "message": "",
    "stacktrace": "",
    "data": {
      "text": "Message from window.alert"
    }
  }
}
```

In most [clients](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Clients) the error would be represented by some sort of error _type_ or _object representation_. In Python it is represented as a [`WebDriverException`](https://www.selenium.dev/selenium/docs/api/py/selenium_common/selenium.common.exceptions.html), in Node.js as a [`WebDriverError`](https://www.selenium.dev/selenium/docs/api/javascript/WebDriverError.html), and in Java also as a [`WebDriverException`](https://www.selenium.dev/selenium/docs/api/java/org/openqa/selenium/WebDriverException.html).

## Table of errors

| Error type                                                                                        | HTTP status code                                 | Description                                                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`element click intercepted`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/ElementClickIntercepted) | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | The [Element Click](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/ElementClick) [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) could not be completed because the [element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) receiving the events is obscuring the element that was requested clicked. |
| [`element not interactable`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/ElementNotInteractable)   | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) could not be completed because the element is not pointer- or keyboard interactable.                                                                                                                                                       |
| [`insecure certificate`](Web-WebDriver-Reference-Errors-InsecureCertificate--856ab779c6.md)          | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | Navigation caused the user agent to hit a certificate warning, which is usually the result of an expired or invalid TLS certificate.                                                                                                                                                                |
| [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)                  | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | The arguments passed to a [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) are either invalid or malformed.                                                                                                                                                                                   |
| [`invalid cookie domain`](Web-WebDriver-Reference-Errors-InvalidCookieDomain--cbdf65f63c.md)         | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | An illegal attempt was made to set a cookie under a different domain than the current page.                                                                                                                                                                                                         |
| [`invalid element state`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidElementState)         | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) could not be completed because the element is in an invalid state, e.g., attempting to [clear](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/ElementClear) an element that isn't both editable and resettable.                                       |
| [`invalid selector`](Web-WebDriver-Reference-Errors-InvalidSelector--3888907d68.md)                  | [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)           | An element retrieval command provided an unknown selector strategy.                                                                                                                                                                                                                                 |
| [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)               | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | Given session ID is not recognized, meaning the session either does not exist of that it's not active. Note that a session that [has been deleted](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/DeleteSession) cannot be re-used.                                                                            |
| [`javascript error`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/JavaScriptError)                  | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | An error occurred while executing JavaScript supplied by the user.                                                                                                                                                                                                                                  |
| [`move target out of bounds`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/MoveTargetOutOfBounds)   | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | The target for mouse interaction is not in the browser's viewport and cannot be brought into that viewport.                                                                                                                                                                                         |
| [`no such alert`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchAlert)                         | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | An attempt was made to operate on a user prompt when one was not open.                                                                                                                                                                                                                              |
| [`no such cookie`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchCookie)                       | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | No cookie matching the given path name was found among the [cookies](https://developer.mozilla.org/en-US/docs/Glossary/Cookie) of the current [document](../web-api/Web-API-Document--50ea3a2869.md).                                                                                                                                          |
| [`no such element`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchElement)                     | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | An element could not be located on the page using the given search parameters.                                                                                                                                                                                                                      |
| [`no such frame`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchFrame)                         | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) to switch to a frame could not be satisfied because the frame could not be found.                                                                                                                                                          |
| [`no such window`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchWindow)                       | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) to switch to a window could not be satisfied because the window could not be found.                                                                                                                                                        |
| [`script timeout`](Web-WebDriver-Reference-Errors-ScriptTimeout--c3967c5e79.md)                      | [408 Request Timeout](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408%20Request%20Timeout)       | A script did not complete before its timeout expired.                                                                                                                                                                                                                                               |
| [`session not created`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/SessionNotCreated)             | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | A new session could not be created, either because the browser could not be started or because the provided [capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) to start the session did not match.                                                                                    |
| [`stale element reference`](Web-WebDriver-Reference-Errors-StaleElementReference--9993248505.md)     | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) failed because the referenced [element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) is no longer attached to the DOM.                                                                                                                  |
| [`timeout`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/Timeout)                                   | [408 Request Timeout](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408%20Request%20Timeout)       | An operation did not complete before its timeout expired.                                                                                                                                                                                                                                           |
| [`unable to set cookie`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnableToSetCookie)            | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) to set a cookie's value could not be satisfied.                                                                                                                                                                                            |
| [`unable to capture screen`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnableToCaptureScreen)    | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | A screen capture was made impossible.                                                                                                                                                                                                                                                               |
| [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)         | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | A modal dialog was open, blocking this operation.                                                                                                                                                                                                                                                   |
| [`unknown command`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnknownCommand)                    | [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)             | A [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) could not be executed because the driver was unaware of it.                                                                                                                                                                                |
| [`unknown error`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnknownError)                        | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | An unknown error occurred in the driver while processing the [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command).                                                                                                                                                                                |
| [`unknown method`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnknownMethod)                      | [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405%20Method%20Not%20Allowed)    | The requested [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) matched a known URL but did not match a method for that URL.                                                                                                                                                                   |
| [`unsupported operation`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnsupportedOperation)        | [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error) | Indicates that a [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) that should have executed properly cannot be supported for some reason.                                                                                                                                                     |

## See also

- [WebDriver responses](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Response)
- [WebDriver commands](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands)
