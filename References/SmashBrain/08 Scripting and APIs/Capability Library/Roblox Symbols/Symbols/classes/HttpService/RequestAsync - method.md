---
title: HttpService:RequestAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HttpService/methods/HttpService:RequestAsync
owner: HttpService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HttpService.yaml
source_sha256: ad954b84482e5a4f7af6fbd112a17cf3b497dd97c8430756b97e05382d483ee6
member_sha256: 70776e908446a134dac8a49505f5648dc083b3e613c8ea45afc18b2957f99f46
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HttpService:RequestAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#httpservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HttpService:RequestAsync(requestOptions: Dictionary) -> Dictionary
```

Sends an HTTP request using any HTTP method given a dictionary of
information.

This method sends an HTTP request using a dictionary to specify the
request data, such as the target URL, method, headers, and request body
data. It returns a dictionary that describes the response data received.
Optionally, the request can be compressed using [HttpCompression](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HttpCompression.md).

##### Request dictionary fields

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Required</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>Url</code></td>
            <td>String</td>
            <td>yes</td>
            <td>The target URL for this request. Must use <code>http</code> or <code>https</code> protocols.</td>
        </tr>
        <tr>
            <td><code>Method</code></td>
            <td>String</td>
            <td>no</td>
            <td>The HTTP method being used by this request, most often <code>GET</code> or <code>POST</code>.</td>
        </tr>
        <tr>
            <td><code>Headers</code></td>
            <td>Dictionary</td>
            <td>no</td>
            <td>A dictionary of headers to be used with this request. Most HTTP headers are accepted here, but not all.</td>
        </tr>
        <tr>
            <td><code>Body</code></td>
            <td>String</td>
            <td>no</td>
            <td>The request body. Can be any string, including binary data. Must be excluded when using the <code>GET</code> or <code>HEAD</code> HTTP methods. It might be necessary to specify the <code>Content-Type</code> header when sending JSON or other formats.</td>
        </tr>
        <tr>
            <td><code>Compress</code></td>
            <td><code>Enum.HttpCompression</code></td>
            <td>no</td>
            <td>An optional compression field that will compress the data in the request. The value can either be <code>Enum.HttpCompression.None</code> or <code>Enum.HttpCompression.Gzip</code>.</td>
        </tr>
        <tr>
            <td><code>Timeout</code></td>
            <td>Integer</td>
            <td>no</td>
            <td>An optional timeout value in seconds to make requests time out more quickly. Values must be greater than zero and no greater than the default request timeout. This can be useful when debugging hanging requests.</td>
        </tr>
    </tbody>
</table>

##### Supported HTTP methods

The HTTP request methods specify the purpose of the request being made and
what is expected if the request is successful. For instance, the `GET`
request method tells the server at the requested address that a resource
is being requested and, if it succeeds, the resource at that address will
be returned. Similarly, the `HEAD` request method does the same except the
server knows to return a response without a `Body` element.

<table>
    <thead>
        <tr>
            <th>Method</th>
            <th>Description</th>
            <th>Safe</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>GET</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/GET">&#9432;</a></td>
            <td>The <code>GET</code> method requests the resource at the specified address. Does not support use of the <code>Body</code> parameter.</td>
            <td>Yes</td>
        </tr>
        <tr>
            <td><code>HEAD</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/HEAD">&#9432;</a></td>
            <td>The <code>HEAD</code> method requests a response identical to a <code>GET</code> request, but with no response body. Does not support use of the <code>Body</code> parameter.</td>
            <td>Yes</td>
        </tr>
        <tr>
            <td><code>POST</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/POST">&#9432;</a></td>
            <td>The <code>POST</code> method submits the supplied <code>Body</code> data to the requested address.</td>
            <td>No</td>
        </tr>
        <tr>
            <td><code>PUT</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/PUT">&#9432;</a></td>
            <td>The <code>PUT</code> method replaces all current iterations of the resource specified within the supplied <code>Body</code> data.</td>
            <td>No</td>
        </tr>
        <tr>
            <td><code>DELETE</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/DELETE">&#9432;</a></td>
            <td>The <code>DELETE</code> method deletes the resource specified in the supplied <code>Body</code> data at the requested address.</td>
            <td>No</td>
        </tr>
        <tr>
            <td><code>OPTIONS</code>&nbsp;&nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/OPTIONS">&#9432;</a></td>
            <td>The <code>OPTIONS</code> method requests the permitted communication options for the supplied address.</td>
            <td>Yes</td>
        </tr>
        <tr>
            <td><code>TRACE</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/TRACE">&#9432;</a></td>
            <td>The <code>TRACE</code> method performs a message loop-back test along the path to the resource specified in the supplied <code>Body</code> data.</td>
            <td>Yes</td>
        </tr>
        <tr>
            <td><code>PATCH</code> &nbsp;<a href="https://developer.mozilla.org/docs/Web/HTTP/Methods/PATCH">&#9432;</a></td>
            <td>The <code>PATCH</code> method applies partial changes to the resource specified in the supplied <code>Body</code> data at the requested address.</td>
            <td>No</td>
        </tr>
    </tbody>
</table>

##### HTTP headers

In the request dictionary, you can specify custom HTTP headers to use in
the request. However, some headers cannot be specified. For example,
`Content-Length` is determined from the request body. `User-Agent` and
`Roblox-Id` are locked by Roblox. Other headers like `Accept` or
`Cache-Control` use default values but can be overridden. More commonly,
some REST APIs may require API keys or other service authentication to be
specified in request headers.

The `RequestAsync()` method does not detect the format of body content.
Many web servers require the `Content-Type` header be set appropriately
when sending certain formats. Other methods of [HttpService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) use the
[HttpContentType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HttpContentType.md) enum; for this method set the `Content-Type` header
appropriately: `text/plain`, `text/xml`, `application/xml`,
`application/json` or `application/x-www-form-urlencoded` are replacement
`Content-Type` header values for the respective enum values.

##### Response dictionary fields

`RequestAsync()` returns a dictionary containing the following fields:

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>Success</code></td>
            <td>Boolean</td>
            <td>The success status of the request. This is true if and only if the <code>StatusCode</code> lies within the range <code>200</code>-<code>299</code>.</td>
        </tr>
        <tr>
            <td><code>StatusCode</code></td>
            <td>Integer</td>
            <td>The HTTP response code identifying the status of the response.</td>
        </tr>
        <tr>
            <td><code>StatusMessage</code></td>
            <td>String</td>
            <td>The status message that was sent back.</td>
        </tr>
        <tr>
            <td><code>Headers</code></td>
            <td>Dictionary</td>
            <td>A dictionary of headers that were set in this response.</td>
        </tr>
        <tr>
            <td><code>Body</code></td>
            <td></td>
            <td>The request body (content) received in the response.</td>
        </tr>
    </tbody>
</table>

##### Error Cases

`RequestAsync()` raises an error if the response times out or if the
target server rejects the request. If a web service goes down for some
reason, it can cause scripts that use this method to stop functioning
altogether. It is often a good idea to wrap calls to this method in
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) and gracefully handle failure cases if the
required information isn't available.

##### Limitations

The current limitation for sending and receiving **external** HTTP
requests is 500 requests per minute. There is also a separate limit of
2500 requests per minute for
[Open Cloud requests](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/http-service.md).
Requests over these thresholds will fail.

### Parameters

**requestOptions** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary containing information to be requested from the server
specified.

### Returns

**Result 1** — `Dictionary`

A dictionary containing response information from the server
specified.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "sending-an-http-request",
  "OpenCloud-via-HttpService"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HttpService#RequestAsync) · [Exact member record](../../../Records/Members/49524bf9ec28074af679.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
