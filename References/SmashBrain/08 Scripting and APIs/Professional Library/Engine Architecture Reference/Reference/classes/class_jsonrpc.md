---
title: "Godot 4.7 - JSONRPC"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_jsonrpc.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_jsonrpc.rst) · [Unmodified local source](../../Source%20Files/classes/class_jsonrpc.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# JSONRPC


**Inherits:** [Object](class_object.md)

**Inherited By:** [GDScriptLanguageProtocol](class_gdscriptlanguageprotocol.md)

A helper to handle dictionaries which look like JSONRPC documents.



## Description


[JSON-RPC](https://www.jsonrpc.org/) is a standard which wraps a method call in a [JSON](class_json.md) object. The object has a particular structure and identifies which method is called, the parameters to that function, and carries an ID to keep track of responses. This class implements that standard on top of [Dictionary](class_dictionary.md); you will have to convert between a [Dictionary](class_dictionary.md) and [JSON](class_json.md) with other functions.



## Methods




```text
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`make_notification<class_JSONRPC_method_make_notification>`\ (\ method\: :ref:`String<class_String>`, params\: :ref:`Variant<class_Variant>`\ )                                               |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`make_request<class_JSONRPC_method_make_request>`\ (\ method\: :ref:`String<class_String>`, params\: :ref:`Variant<class_Variant>`, id\: :ref:`Variant<class_Variant>`\ )                     |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`make_response<class_JSONRPC_method_make_response>`\ (\ result\: :ref:`Variant<class_Variant>`, id\: :ref:`Variant<class_Variant>`\ )                                                         |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`make_response_error<class_JSONRPC_method_make_response_error>`\ (\ code\: :ref:`int<class_int>`, message\: :ref:`String<class_String>`, id\: :ref:`Variant<class_Variant>` = null\ ) |const| |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`       | :ref:`process_action<class_JSONRPC_method_process_action>`\ (\ action\: :ref:`Variant<class_Variant>`, recurse\: :ref:`bool<class_bool>` = false\ )                                                |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`         | :ref:`process_string<class_JSONRPC_method_process_string>`\ (\ action\: :ref:`String<class_String>`\ )                                                                                             |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_method<class_JSONRPC_method_set_method>`\ (\ name\: :ref:`String<class_String>`, callback\: :ref:`Callable<class_Callable>`\ )                                                           |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ErrorCode**: `🔗`




The request could not be parsed as it was not valid by JSON standard ([JSON.parse()](class_json.md) failed).




A method call was requested but the request's format is not valid.




A method call was requested but no function of that name existed in the JSONRPC subclass.




A method call was requested but the given method parameters are not valid. Not used by the built-in JSONRPC.




An internal error occurred while processing the request. Not used by the built-in JSONRPC.


----



## Method Descriptions





Returns a dictionary in the form of a JSON-RPC notification. Notifications are one-shot messages which do not expect a response.

- `method`: Name of the method being called.

- `params`: An array or dictionary of parameters being passed to the method.


----




Returns a dictionary in the form of a JSON-RPC request. Requests are sent to a server with the expectation of a response. The ID field is used for the server to specify which exact request it is responding to.

- `method`: Name of the method being called.

- `params`: An array or dictionary of parameters being passed to the method.

- `id`: Uniquely identifies this request. The server is expected to send a response with the same ID.


----




When a server has received and processed a request, it is expected to send a response. If you did not want a response then you need to have sent a Notification instead.

- `result`: The return value of the function which was called.

- `id`: The ID of the request this response is targeted to.


----




Creates a response which indicates a previous reply has failed in some way.

- `code`: The error code corresponding to what kind of error this is. See the `ErrorCode` constants.

- `message`: A custom message about this error.

- `id`: The request this error is a response to.


----




Given a Dictionary which takes the form of a JSON-RPC request: unpack the request and run it. Methods are resolved by looking at the field called "method" and looking for an equivalently named function in the JSONRPC object. If one is found that method is called.

To add new supported methods extend the JSONRPC class and call `process_action()` on your subclass.

\ `action`: The action to be run, as a Dictionary in the form of a JSON-RPC request or notification.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_method**\ (\ name\: [String](class_string.md), callback\: [Callable](class_callable.md)\ ) `🔗`

Registers a callback for the given method name.

- `name`: The name that clients can use to access the callback.

- `callback`: The callback which will handle the specified method.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [GDScriptLanguageProtocol](class_gdscriptlanguageprotocol.md) · [JSON](class_json.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [Variant](class_variant.md) · [int](class_int.md) · [bool](class_bool.md) · [Callable](class_callable.md)
