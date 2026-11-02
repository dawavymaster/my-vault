---
title: "Godot 4.7 - Making HTTP requests"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/networking/http_request_class.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/networking/http_request_class.rst) · [Unmodified local source](../../../Source%20Files/tutorials/networking/http_request_class.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Making HTTP requests



## Why use HTTP?


[HTTP requests](https://developer.mozilla.org/en-US/docs/Web/HTTP) are useful
to communicate with web servers and other non-Godot programs.

Compared to Godot's other networking features (like
HTTP requests have more overhead and take more time to get going,
so they aren't suited for real-time communication, and aren't great to send
lots of small updates as is common for multiplayer gameplay.

HTTP, however, offers interoperability with external
web resources and is great at sending and receiving large amounts
of data, for example to transfer files like game assets. These assets can then
be loaded using

So HTTP may be useful for your game's login system, lobby browser,
to retrieve some information from the web or to download game assets.


## HTTP requests in Godot


The [HTTPRequest](../../classes/class_httprequest.md) node is the easiest way to make HTTP requests in Godot.
It is backed by the more low-level [HTTPClient](../../classes/class_httpclient.md),
for which a tutorial is available [here](http_client_class.md).

For this example, we will make an HTTP request to GitHub to retrieve the name
of the latest Godot release.


**Warning:** 


    When exporting to **Android**, make sure to enable the **Internet**
    permission in the Android export preset before exporting the project or
    using one-click deploy. Otherwise, network communication of any kind will be
    blocked by the Android OS.


## Preparing the scene


Create a new empty scene, add a root [Node](../../classes/class_node.md) and add a script to it.
Then add an [HTTPRequest](../../classes/class_httprequest.md) node as a child.


[Source image: rest_api_scene.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/networking/img/rest_api_scene.webp)



## Scripting the request


When the project is started (so in `_ready()`), we're going to send an HTTP request
to Github using our [HTTPRequest](../../classes/class_httprequest.md) node,
and once the request completes, we're going to parse the returned JSON data,
look for the `name` field and print that to console.



```gdscript
extends Node

func _ready():
    $HTTPRequest.request_completed.connect(_on_request_completed)
    $HTTPRequest.request("https://api.github.com/repos/godotengine/godot/releases/latest")

func _on_request_completed(result, response_code, headers, body):
    var json = JSON.parse_string(body.get_string_from_utf8())
    print(json["name"])
```


```csharp
using Godot;
using System.Text;

public partial class MyNode : Node
{
    public override void _Ready()
    {
        HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
        httpRequest.RequestCompleted += OnRequestCompleted;
        httpRequest.Request("https://api.github.com/repos/godotengine/godot/releases/latest");
    }

    private void OnRequestCompleted(long result, long responseCode, string[] headers, byte[] body)
    {
        Godot.Collections.Dictionary json = Json.ParseString(Encoding.UTF8.GetString(body)).AsGodotDictionary();
        GD.Print(json["name"]);
    }
}
```

Save the script and the scene, and run the project.
The name of the most recent Godot release on Github should be printed to the output log.
For more information on parsing JSON, see the class references for [JSON](../../classes/class_json.md).

Note that you may want to check whether the `result` equals `RESULT_SUCCESS`
and whether a JSON parsing error occurred, see the JSON class reference and

You have to wait for a request to finish before sending another one.
Making multiple request at once requires you to have one node per request.
A common strategy is to create and delete HTTPRequest nodes at runtime as necessary.


## Sending data to the server


Until now, we have limited ourselves to requesting data from a server.
But what if you need to send data to the server? Here is a common way of doing it:



```gdscript
var json = JSON.stringify(data_to_send)
var headers = ["Content-Type: application/json"]
$HTTPRequest.request(url, headers, HTTPClient.METHOD_POST, json)
```


```csharp
string json = Json.Stringify(dataToSend);
string[] headers = ["Content-Type: application/json"];
HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
httpRequest.Request(url, headers, HttpClient.Method.Post, json);
```


## Setting custom HTTP headers


Of course, you can also set custom HTTP headers. These are given as a string array,
with each string containing a header in the format `"header: value"`.
For example, to set a custom user agent (the HTTP `User-Agent` header) you could use the following:



```gdscript
$HTTPRequest.request("https://api.github.com/repos/godotengine/godot/releases/latest", ["User-Agent: YourCustomUserAgent"])
```


```csharp
HttpRequest httpRequest = GetNode<HttpRequest>("HTTPRequest");
httpRequest.Request("https://api.github.com/repos/godotengine/godot/releases/latest", ["User-Agent: YourCustomUserAgent"]);
```


**Danger:** 


    Be aware that someone might analyse and decompile your released application and
    thus may gain access to any embedded authorization information like tokens, usernames or passwords.
    That means it is usually not a good idea to embed things such as database
    access credentials inside your game. Avoid providing information useful to an attacker whenever possible.

Related: [Networking hub](../../../Topic%20Hubs/Networking.md) · [Library index](../../../INDEX.md) · [High-level multiplayer](high_level_multiplayer.md) · [Runtime file loading and saving](../io/runtime_file_loading_and_saving.md) · [HTTPRequest](../../classes/class_httprequest.md) · [HTTPClient](../../classes/class_httpclient.md) · [HTTP client class](http_client_class.md) · [Node](../../classes/class_node.md) · [JSON](../../classes/class_json.md)
