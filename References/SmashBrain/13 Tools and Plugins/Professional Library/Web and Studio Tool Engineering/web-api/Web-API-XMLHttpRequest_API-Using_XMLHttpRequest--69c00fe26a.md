---
title: MDN — Using XMLHttpRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_XMLHttpRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ff811a6dfc19ec9447bd7b0b7f3ccb6373fe9ad642b15270c8375d2ef029ebd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1435
---

# MDN — Using XMLHttpRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: lastModified property](Web-API-Document-lastModified--895e9ddca7.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [ProgressEvent](Web-API-ProgressEvent--76bc4dd6ff.md) · [Window: unload event](Web-API-Window-unload_event--c3a1465529.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_XMLHttpRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/using_xmlhttprequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/using_xmlhttprequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.XMLHttpRequest`

## Reference text

[MDN DefaultAPISidebar — XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_XMLHttpRequest)

In this guide, we'll take a look at how to use [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) to issue [HTTP](../web-http/Web-HTTP--b32a60486b.md) requests in order to exchange data between the website and a server.

Examples of both common and more obscure use cases for `XMLHttpRequest` are included.

To send an HTTP request:

1. Create an `XMLHttpRequest` object
2. Open a URL
3. Send the request.

After the transaction completes, the `XMLHttpRequest` object will contain useful information such as the response body and the [HTTP status](../web-http/Web-HTTP-Reference-Status--c471266999.md) of the result.

```js
function reqListener() {
  console.log(this.responseText);
}

const req = new XMLHttpRequest();
req.addEventListener("load", reqListener);
req.open("GET", "http://www.example.org/example.txt");
req.send();
```

## Types of requests

A request made via `XMLHttpRequest` can fetch the data in one of two ways, asynchronously or synchronously. The type of request is dictated by the optional `async` argument (the third argument) that is set on the [XMLHttpRequest.open()](Web-API-XMLHttpRequest-open--b9a270df80.md) method. If this argument is `true` or not specified, the `XMLHttpRequest` is processed asynchronously, otherwise the process is handled synchronously. A detailed discussion and demonstrations of these two types of requests can be found on the [synchronous and asynchronous requests](Web-API-XMLHttpRequest_API-Synchronous_and_Asynchronous_Requests--46d0f613f2.md) page. You can't use synchronous requests outside web workers as it freezes the main interface.

> [!NOTE]
> The constructor `XMLHttpRequest` isn't limited to only XML documents. It starts with **"XML"** because when it was created the main format that was originally used for asynchronous data exchange was XML.

## Handling responses

There are several types of [response attributes](https://xhr.spec.whatwg.org/) defined for the [XMLHttpRequest()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/XMLHttpRequest) constructor. These tell the client making the `XMLHttpRequest` important information about the status of the response. Some cases where dealing with non-text response types may involve some manipulation and analysis are outlined in the following sections.

### Analyzing and manipulating the responseXML property

If you use `XMLHttpRequest` to get the content of a remote XML document, the [responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) property will be a DOM object containing a parsed XML document. This could prove difficult to manipulate and analyze. There are four primary ways of analyzing this XML document:

1. Using [XPath](../web-xml/Web-XML-XPath--ac7adad541.md) to address (or point to) parts of it.
2. Manually [Parsing and serializing XML](../web-xml/Web-XML-Guides-Parsing_and_serializing_XML--cc0cd4a0df.md) to strings or objects.
3. Using [XMLSerializer](Web-API-XMLSerializer--bed5291999.md) to serialize **DOM trees to strings or to files**.
4. [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can be used if you always know the content of the XML document beforehand. You might want to remove line breaks, if you use `RegExp` to scan with regard to line breaks. However, this method is a "last resort" since if the XML code changes slightly, the method will likely fail.

> [!NOTE]
> `XMLHttpRequest` can now interpret HTML for you, using the [responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) property. Read the article about [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md) to learn how to do this.

### Processing a `responseText` property containing an HTML document

If you use `XMLHttpRequest` to get the content of a remote HTML webpage, the [responseText](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText) property is a string containing the raw HTML. This could prove difficult to manipulate and analyze. There are three primary ways to analyze and parse this raw HTML string:

1. Use the `XMLHttpRequest.responseXML` property as covered in the article [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md).
2. Inject the content into the body of a [document fragment](Web-API-DocumentFragment--bb1a5af191.md) via `fragment.body.innerHTML` and traverse the DOM of the fragment.
3. [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) can be used if you always know the content of the HTML `responseText` beforehand. You might want to remove line breaks, if you use `RegExp` to scan with regard to line breaks. However, this method is a "last resort" since if the HTML code changes slightly, the method will likely fail.

## Handling binary data

Although [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) is most commonly used to send and receive textual data, it can be used to send and receive binary content. There are several well tested methods for coercing the response of an `XMLHttpRequest` into sending binary data. These involve utilizing the [overrideMimeType()](Web-API-XMLHttpRequest-overrideMimeType--9019a19f73.md) method on the `XMLHttpRequest` object and is a workable solution.

```js
const req = new XMLHttpRequest();
req.open("GET", url);
// retrieve data unprocessed as a binary string
req.overrideMimeType("text/plain; charset=x-user-defined");
/* … */
```

However, more modern techniques are available, since the [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) attribute now supports a number of additional content types, which makes sending and receiving binary data much easier.

For example, consider this snippet, which uses the `responseType` of `"arraybuffer"` to fetch the remote content into an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) object, which stores the raw binary data.

```js
const req = new XMLHttpRequest();

req.onload = (e) => {
  const arraybuffer = req.response; // not responseText
  /* … */
};
req.open("GET", url);
req.responseType = "arraybuffer";
req.send();
```

For more examples check out the [Sending and Receiving Binary Data](Web-API-XMLHttpRequest_API-Sending_and_Receiving_Binary_Data--67896c24bc.md) page.

## Monitoring progress

`XMLHttpRequest` provides the ability to listen to various events that can occur while the request is being processed. This includes periodic progress notifications, error notifications, and so forth.

Support for DOM [progress](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event) event monitoring of `XMLHttpRequest` transfers follows the [specification for progress events](https://xhr.spec.whatwg.org/#interface-progressevent): these events implement the [ProgressEvent](Web-API-ProgressEvent--76bc4dd6ff.md) interface. The actual events you can monitor to determine the state of an ongoing transfer are:

- [progress](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event)
  - : The amount of data that has been retrieved has changed.
- [load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event)
  - : The transfer is complete; all data is now in the `response`

```js
const req = new XMLHttpRequest();

req.addEventListener("progress", updateProgress);
req.addEventListener("load", transferComplete);
req.addEventListener("error", transferFailed);
req.addEventListener("abort", transferCanceled);

req.open();

// …

// progress on transfers from the server to the client (downloads)
function updateProgress(event) {
  if (event.lengthComputable) {
    const percentComplete = (event.loaded / event.total) * 100;
    // …
  } else {
    // Unable to compute progress information since the total size is unknown
  }
}

function transferComplete(evt) {
  console.log("The transfer is complete.");
}

function transferFailed(evt) {
  console.log("An error occurred while transferring the file.");
}

function transferCanceled(evt) {
  console.log("The transfer has been canceled by the user.");
}
```

We add event listeners for the various events that are sent while performing a data transfer using `XMLHttpRequest`.

> [!NOTE]
> You need to add the event listeners before calling `open()` on the request. Otherwise the `progress` events will not fire.

The progress event handler, specified by the `updateProgress()` function in this example, receives the total number of bytes to transfer as well as the number of bytes transferred so far in the event's `total` and `loaded` fields. However, if the `lengthComputable` field is false, the total length is not known and will be zero.

Progress events exist for both download and upload transfers. The download events are fired on the `XMLHttpRequest` object itself, as shown in the above sample. The upload events are fired on the `XMLHttpRequest.upload` object, as shown below:

```js
const req = new XMLHttpRequest();

req.upload.addEventListener("progress", updateProgress);
req.upload.addEventListener("load", transferComplete);
req.upload.addEventListener("error", transferFailed);
req.upload.addEventListener("abort", transferCanceled);

req.open();
```

> [!NOTE]
> Progress events are not available for the
> `file:` protocol.

Progress events come in for every chunk of data received, including the last chunk in cases in which the last packet is received and the connection closed before the progress event is fired. In this case, the progress event is automatically fired when the load event occurs for that packet. This lets you now reliably monitor progress by only watching the "progress" event.

One can also detect all three load-ending conditions (`abort`,
`load`, or `error`) using the `loadend` event:

```js
req.addEventListener("loadend", loadEnd);

function loadEnd(e) {
  console.log(
    "The transfer finished (although we don't know if it succeeded or not).",
  );
}
```

Note there is no way to be certain, from the information received by the `loadend` event, as to which condition caused the operation to terminate; however, you can use this to handle tasks that need to be performed in all end-of-transfer scenarios.

## Get last modified date

```js
function getHeaderTime() {
  console.log(this.getResponseHeader("Last-Modified")); // A valid GMTString date or null
}

const req = new XMLHttpRequest();
req.open(
  "HEAD", // use HEAD when you only need the headers
  "your-page.html",
);
req.onload = getHeaderTime;
req.send();
```

### Do something when last modified date changes

Let's create two functions:

```js
function getHeaderTime() {
  const lastVisit = parseFloat(
    window.localStorage.getItem(`lm_${this.filepath}`),
  );
  const lastModified = Date.parse(this.getResponseHeader("Last-Modified"));

  if (isNaN(lastVisit) || lastModified > lastVisit) {
    window.localStorage.setItem(`lm_${this.filepath}`, Date.now());
    isFinite(lastVisit) && this.callback(lastModified, lastVisit);
  }
}

function ifHasChanged(URL, callback) {
  const req = new XMLHttpRequest();
  req.open("HEAD" /* use HEAD - we only need the headers! */, URL);
  req.callback = callback;
  req.filepath = URL;
  req.onload = getHeaderTime;
  req.send();
}
```

And to test:

```js
// Let's test the file "your-page.html"
ifHasChanged("your-page.html", function (modified, visit) {
  console.log(
    `The page '${this.filepath}' has been changed on ${new Date(
      modified,
    ).toLocaleString()}!`,
  );
});
```

If you want to know if the current page has changed, refer to the article about [document.lastModified](Web-API-Document-lastModified--895e9ddca7.md).

## Cross-site XMLHttpRequest

Modern browsers support cross-site requests by implementing the [Cross-Origin Resource Sharing](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) (CORS) standard. As long as the server is configured to allow requests from your web application's origin, `XMLHttpRequest` will work. Otherwise, an `INVALID_ACCESS_ERR` exception is thrown.

## Bypassing the cache

A cross-browser compatible approach to bypassing the cache is appending a timestamp to the URL, being sure to include a "?" or "&" as appropriate. For example:

```plain
http://example.com/bar.html -> http://example.com/bar.html?12345
http://example.com/bar.html?foobar=baz -> http://example.com/bar.html?foobar=baz&12345
```

As the local cache is indexed by URL, this causes every request to be unique, thereby bypassing the cache.

You can automatically adjust URLs using the following code:

```js
const req = new XMLHttpRequest();

req.open("GET", url + (/\?/.test(url) ? "&" : "?") + new Date().getTime());
req.send(null);
```

## Security

The recommended way to enable cross-site scripting is to use the `Access-Control-Allow-Origin` HTTP header in the response to the XMLHttpRequest.

### XMLHttpRequests being stopped

If you conclude with an XMLHttpRequest receiving `status=0` and `statusText=null`, this means the request was not allowed to be performed. It was [`UNSENT`](https://xhr.spec.whatwg.org/#dom-xmlhttprequest-unsent). A likely cause for this is when the `XMLHttpRequest` origin (at the creation of the XMLHttpRequest) has changed when the XMLHttpRequest is subsequently `open()`. This case can happen, for example, when one has an XMLHttpRequest that gets fired on an onunload event for a window, the expected XMLHttpRequest is created when the window to be closed is still there, and finally sending the request (in other words, `open()`) when this window has lost its focus and another window gains focus. The most effective way to avoid this problem is to set a listener on the new window's [DOMActivate](https://developer.mozilla.org/en-US/docs/Web/API/Element/DOMActivate_event) event which is set once the terminated window has its [unload](Web-API-Window-unload_event--c3a1465529.md) event triggered.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_XMLHttpRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_XMLHttpRequest)

## See also

- [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md)
- [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md)
- [HTTP access control](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [XMLHttpRequest - REST and the Rich User Experience](https://www.peej.co.uk/articles/rich-user-experience.html)
- [The `XMLHttpRequest` object: WHATWG specification](https://xhr.spec.whatwg.org/)
