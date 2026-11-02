---
title: "Godot 4.7 - HTTPRequest"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_httprequest.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_httprequest.rst) · [Unmodified local source](../../Source%20Files/classes/class_httprequest.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# HTTPRequest


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

A node with the ability to send HTTP(S) requests.



## Description


A node with the ability to send HTTP requests. Uses [HTTPClient](class_httpclient.md) internally.

Can be used to make HTTP requests, i.e. download or upload files or web content via HTTP.

**Warning:** See the notes and warnings on [HTTPClient](class_httpclient.md) for limitations, especially regarding TLS security.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.

**Example:** Contact a REST API and print one of its returned fields:




```gdscript
func _ready():
    # Create an HTTP request node and connect its completion signal.
    var http_request = HTTPRequest.new()
    add_child(http_request)
    http_request.request_completed.connect(self._http_request_completed)

    # Perform a GET request. The URL below returns JSON as of writing.
    var error = http_request.request("https://httpbin.org/get")
    if error != OK:
        push_error("An error occurred in the HTTP request.")

    # Perform a POST request. The URL below returns JSON as of writing.
    # Note: Don't make simultaneous requests using a single HTTPRequest node.
    # The snippet below is provided for reference only.
    var body = JSON.stringify({"name": "Godette"})
    error = http_request.request("https://httpbin.org/post", [], HTTPClient.METHOD_POST, body)
    if error != OK:
        push_error("An error occurred in the HTTP request.")

# Called when the HTTP request is completed.
func _http_request_completed(result, response_code, headers, body):
    var json = JSON.new()
    json.parse(body.get_string_from_utf8())
    var response = json.get_data()

    # Will print the user agent string used by the HTTPRequest node (as recognized by httpbin.org).
    print(response.headers["User-Agent"])
```


```csharp
public override void _Ready()
{
    // Create an HTTP request node and connect its completion signal.
    var httpRequest = new HttpRequest();
    AddChild(httpRequest);
    httpRequest.RequestCompleted += HttpRequestCompleted;

    // Perform a GET request. The URL below returns JSON as of writing.
    Error error = httpRequest.Request("https://httpbin.org/get");
    if (error != Error.Ok)
    {
        GD.PushError("An error occurred in the HTTP request.");
    }

    // Perform a POST request. The URL below returns JSON as of writing.
    // Note: Don't make simultaneous requests using a single HTTPRequest node.
    // The snippet below is provided for reference only.
    string body = Json.Stringify(new Godot.Collections.Dictionary
    {
        { "name", "Godette" }
    });
    error = httpRequest.Request("https://httpbin.org/post", null, HttpClient.Method.Post, body);
    if (error != Error.Ok)
    {
        GD.PushError("An error occurred in the HTTP request.");
    }
}

// Called when the HTTP request is completed.
private void HttpRequestCompleted(long result, long responseCode, string[] headers, byte[] body)
{
    var json = new Json();
    json.Parse(body.GetStringFromUtf8());
    var response = json.GetData().AsGodotDictionary();

    // Will print the user agent string used by the HTTPRequest node (as recognized by httpbin.org).
    GD.Print((response["headers"].AsGodotDictionary())["User-Agent"]);
}
```

**Example:** Load an image using **HTTPRequest** and display it:




```gdscript
func _ready():
    # Create an HTTP request node and connect its completion signal.
    var http_request = HTTPRequest.new()
    add_child(http_request)
    http_request.request_completed.connect(self._http_request_completed)

    # Perform the HTTP request. The URL below returns a PNG image as of writing.
    var error = http_request.request("https://placehold.co/512.png")
    if error != OK:
        push_error("An error occurred in the HTTP request.")

# Called when the HTTP request is completed.
func _http_request_completed(result, response_code, headers, body):
    if result != HTTPRequest.RESULT_SUCCESS:
        push_error("Image couldn't be downloaded. Try a different image.")

    var image = Image.new()
    var error = image.load_png_from_buffer(body)
    if error != OK:
        push_error("Couldn't load the image.")

    var texture = ImageTexture.create_from_image(image)

    # Display the image in a TextureRect node.
    var texture_rect = TextureRect.new()
    add_child(texture_rect)
    texture_rect.texture = texture
```


```csharp
public override void _Ready()
{
    // Create an HTTP request node and connect its completion signal.
    var httpRequest = new HttpRequest();
    AddChild(httpRequest);
    httpRequest.RequestCompleted += HttpRequestCompleted;

    // Perform the HTTP request. The URL below returns a PNG image as of writing.
    Error error = httpRequest.Request("https://placehold.co/512.png");
    if (error != Error.Ok)
    {
        GD.PushError("An error occurred in the HTTP request.");
    }
}

// Called when the HTTP request is completed.
private void HttpRequestCompleted(long result, long responseCode, string[] headers, byte[] body)
{
    if (result != (long)HttpRequest.Result.Success)
    {
        GD.PushError("Image couldn't be downloaded. Try a different image.");
    }
    var image = new Image();
    Error error = image.LoadPngFromBuffer(body);
    if (error != Error.Ok)
    {
        GD.PushError("Couldn't load the image.");
    }

    var texture = ImageTexture.CreateFromImage(image);

    // Display the image in a TextureRect node.
    var textureRect = new TextureRect();
    AddChild(textureRect);
    textureRect.Texture = texture;
}
```

**Note:** **HTTPRequest** nodes will automatically handle decompression of response bodies. An `Accept-Encoding` header will be automatically added to each of your requests, unless one is already specified. Any response with a `Content-Encoding: gzip` header will automatically be decompressed and delivered to you as uncompressed bytes.



## Tutorials


- [Making HTTP requests](../tutorials/networking/http_request_class.md)

- [TLS certificates](../tutorials/networking/ssl_certificates.md)



## Properties




```text
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`accept_gzip<class_HTTPRequest_property_accept_gzip>`                 | ``true``  |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`       | :ref:`body_size_limit<class_HTTPRequest_property_body_size_limit>`         | ``-1``    |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`       | :ref:`download_chunk_size<class_HTTPRequest_property_download_chunk_size>` | ``65536`` |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`download_file<class_HTTPRequest_property_download_file>`             | ``""``    |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`       | :ref:`max_redirects<class_HTTPRequest_property_max_redirects>`             | ``8``     |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`   | :ref:`timeout<class_HTTPRequest_property_timeout>`                         | ``0.0``   |
+-----------------------------+----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`use_threads<class_HTTPRequest_property_use_threads>`                 | ``false`` |
+-----------------------------+----------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`cancel_request<class_HTTPRequest_method_cancel_request>`\ (\ )                                                                                                                                                                                                                                                                  |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_body_size<class_HTTPRequest_method_get_body_size>`\ (\ ) |const|                                                                                                                                                                                                                                                            |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_downloaded_bytes<class_HTTPRequest_method_get_downloaded_bytes>`\ (\ ) |const|                                                                                                                                                                                                                                              |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Status<enum_HTTPClient_Status>` | :ref:`get_http_client_status<class_HTTPRequest_method_get_http_client_status>`\ (\ ) |const|                                                                                                                                                                                                                                          |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`request<class_HTTPRequest_method_request>`\ (\ url\: :ref:`String<class_String>`, custom_headers\: :ref:`PackedStringArray<class_PackedStringArray>` = PackedStringArray(), method\: :ref:`Method<enum_HTTPClient_Method>` = 0, request_data\: :ref:`String<class_String>` = ""\ )                                              |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`request_raw<class_HTTPRequest_method_request_raw>`\ (\ url\: :ref:`String<class_String>`, custom_headers\: :ref:`PackedStringArray<class_PackedStringArray>` = PackedStringArray(), method\: :ref:`Method<enum_HTTPClient_Method>` = 0, request_data_raw\: :ref:`PackedByteArray<class_PackedByteArray>` = PackedByteArray()\ ) |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_http_proxy<class_HTTPRequest_method_set_http_proxy>`\ (\ host\: :ref:`String<class_String>`, port\: :ref:`int<class_int>`\ )                                                                                                                                                                                                |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_https_proxy<class_HTTPRequest_method_set_https_proxy>`\ (\ host\: :ref:`String<class_String>`, port\: :ref:`int<class_int>`\ )                                                                                                                                                                                              |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_tls_options<class_HTTPRequest_method_set_tls_options>`\ (\ client_options\: :ref:`TLSOptions<class_TLSOptions>`\ )                                                                                                                                                                                                          |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**request_completed**\ (\ result\: [int](class_int.md), response_code\: [int](class_int.md), headers\: [PackedStringArray](class_packedstringarray.md), body\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Emitted when a request is completed.


----



## Enumerations




enum **Result**: `🔗`




Request successful.




Request failed due to a mismatch between the expected and actual chunked body size during transfer. Possible causes include network errors, server misconfiguration, or issues with chunked encoding.




Request failed while connecting.




Request failed while resolving.




Request failed due to connection (read/write) error.




Request failed on TLS handshake.




Request does not have a response (yet).




Request exceeded its maximum size limit, see `body_size_limit`.




Request failed due to an error while decompressing the response body. Possible causes include unsupported or incorrect compression format, corrupted data, or incomplete transfer.




Request failed (currently unused).




HTTPRequest couldn't open the download file.




HTTPRequest couldn't write to the download file.




Request reached its maximum redirect limit, see `max_redirects`.




Request failed due to a timeout. If you expect requests to take a long time, try increasing the value of `timeout` or setting it to `0.0` to remove the timeout completely.


----



## Property Descriptions






- |void| **set_accept_gzip**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_accepting_gzip**\ (\ )

If `true`, this header will be added to each request: `Accept-Encoding: gzip, deflate` telling servers that it's okay to compress response bodies.

Any Response body declaring a `Content-Encoding` of either `gzip` or `deflate` will then be automatically decompressed, and the uncompressed bytes will be delivered via `request_completed`.

If the user has specified their own `Accept-Encoding` header, then no header will be added regardless of `accept_gzip`.

If `false` no header will be added, and no decompression will be performed on response bodies. The raw bytes of the response body will be returned via `request_completed`.


----





- |void| **set_body_size_limit**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_body_size_limit**\ (\ )

Maximum allowed size for response bodies. If the response body is compressed, this will be used as the maximum allowed size for the decompressed body.


----





- |void| **set_download_chunk_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_download_chunk_size**\ (\ )

The size of the buffer used and maximum bytes to read per iteration. See [HTTPClient.read_chunk_size](class_httpclient.md).

Set this to a lower value (e.g. 4096 for 4 KiB) when downloading small files to decrease memory usage at the cost of download speeds.


----





- |void| **set_download_file**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_download_file**\ (\ )

The file to download into. Will output any received file into it.


----





- |void| **set_max_redirects**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_redirects**\ (\ )

Maximum number of allowed redirects.


----





- |void| **set_timeout**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_timeout**\ (\ )

The duration to wait before a request times out, in seconds (independent of [Engine.time_scale](class_engine.md)). If `timeout` is set to `0.0`, the request will never time out.

For simple requests, such as communication with a REST API, it is recommended to set `timeout` to a value suitable for the server response time (commonly between `1.0` and `10.0`). This will help prevent unwanted timeouts caused by variation in response times while still allowing the application to detect when a request has timed out. For larger requests such as file downloads, it is recommended to set `timeout` to `0.0`, disabling the timeout functionality. This will help prevent large transfers from failing due to exceeding the timeout value.


----





- |void| **set_use_threads**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_threads**\ (\ )

If `true`, multithreading is used to improve performance.


----



## Method Descriptions




|void| **cancel_request**\ (\ ) `🔗`

Cancels the current request.


----




Returns the response body length.

**Note:** Some Web servers may not send a body length. In this case, the value returned will be `-1`. If using chunked transfer encoding, the body length will also be `-1`.


----




Returns the number of bytes this HTTPRequest downloaded.


----




Returns the current status of the underlying [HTTPClient](class_httpclient.md).


----




Creates request on the underlying [HTTPClient](class_httpclient.md). If there is no configuration errors, it tries to connect using [HTTPClient.connect_to_host()](class_httpclient.md) and passes parameters onto [HTTPClient.request()](class_httpclient.md).

Returns [@GlobalScope.OK](class_@globalscope.md) if request is successfully created. (Does not imply that the server has responded), [@GlobalScope.ERR_UNCONFIGURED](class_@globalscope.md) if not in the tree, [@GlobalScope.ERR_BUSY](class_@globalscope.md) if still processing previous request, [@GlobalScope.ERR_INVALID_PARAMETER](class_@globalscope.md) if given string is not a valid URL format, or [@GlobalScope.ERR_CANT_CONNECT](class_@globalscope.md) if not using thread and the [HTTPClient](class_httpclient.md) cannot connect to host.

**Note:** When `method` is [HTTPClient.METHOD_GET](class_httpclient.md), the payload sent via `request_data` might be ignored by the server or even cause the server to reject the request (check [RFC 7231 section 4.3.1](https://datatracker.ietf.org/doc/html/rfc7231#section-4.3.1) for more details). As a workaround, you can send data as a query string in the URL (see [String.uri_encode()](class_string.md) for an example).

**Note:** It's recommended to use transport encryption (TLS) and to avoid sending sensitive information (such as login credentials) in HTTP GET URL parameters. Consider using HTTP POST requests or HTTP headers for such information instead.


----




Creates request on the underlying [HTTPClient](class_httpclient.md) using a raw array of bytes for the request body. If there is no configuration errors, it tries to connect using [HTTPClient.connect_to_host()](class_httpclient.md) and passes parameters onto [HTTPClient.request()](class_httpclient.md).

Returns [@GlobalScope.OK](class_@globalscope.md) if request is successfully created. (Does not imply that the server has responded), [@GlobalScope.ERR_UNCONFIGURED](class_@globalscope.md) if not in the tree, [@GlobalScope.ERR_BUSY](class_@globalscope.md) if still processing previous request, [@GlobalScope.ERR_INVALID_PARAMETER](class_@globalscope.md) if given string is not a valid URL format, or [@GlobalScope.ERR_CANT_CONNECT](class_@globalscope.md) if not using thread and the [HTTPClient](class_httpclient.md) cannot connect to host.


----



|void| **set_http_proxy**\ (\ host\: [String](class_string.md), port\: [int](class_int.md)\ ) `🔗`

Sets the proxy server for HTTP requests.

The proxy server is unset if `host` is empty or `port` is -1.


----



|void| **set_https_proxy**\ (\ host\: [String](class_string.md), port\: [int](class_int.md)\ ) `🔗`

Sets the proxy server for HTTPS requests.

The proxy server is unset if `host` is empty or `port` is -1.


----



|void| **set_tls_options**\ (\ client_options\: [TLSOptions](class_tlsoptions.md)\ ) `🔗`

Sets the [TLSOptions](class_tlsoptions.md) to be used when connecting to an HTTPS server. See [TLSOptions.client()](class_tlsoptions.md).

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [HTTPClient](class_httpclient.md) · [bool](class_bool.md) · [int](class_int.md) · [String](class_string.md) · [float](class_float.md) · [@GlobalScope](class_@globalscope.md) · [PackedStringArray](class_packedstringarray.md) · [PackedByteArray](class_packedbytearray.md) · [TLSOptions](class_tlsoptions.md) · [Engine](class_engine.md) · [Making HTTP requests](../tutorials/networking/http_request_class.md) · [TLS/SSL certificates](../tutorials/networking/ssl_certificates.md)
