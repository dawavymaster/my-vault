---
title: "Godot 4.7 - JSON"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_json.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_json.rst) · [Unmodified local source](../../Source%20Files/classes/class_json.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# JSON


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Helper class for creating and parsing JSON data.



## Description


The **JSON** class enables all data types to be converted to and from a JSON string. This is useful for serializing data, e.g. to save to a file or send over the network.

\ `stringify()` is used to convert any data type into a JSON string.

\ `parse()` is used to convert any existing JSON data into a [Variant](class_variant.md) that can be used within Godot. If successfully parsed, use `data` to retrieve the [Variant](class_variant.md), and use [@GlobalScope.typeof()](class_@globalscope.md) to check if the Variant's type is what you expect. JSON Objects are converted into a [Dictionary](class_dictionary.md), but JSON data can be used to store [Array](class_array.md)\ s, numbers, [String](class_string.md)\ s and even just a boolean.


```text
var data_to_send = ["a", "b", "c"]
var json_string = JSON.stringify(data_to_send)
# Save data
# ...
# Retrieve data
var json = JSON.new()
var error = json.parse(json_string)
if error == OK:
    var data_received = json.data
    if typeof(data_received) == TYPE_ARRAY:
        print(data_received) # Prints the array.
    else:
        print("Unexpected data")
else:
    print("JSON Parse Error: ", json.get_error_message(), " in ", json_string, " at line ", json.get_error_line())
```

Alternatively, you can parse strings using the static `parse_string()` method, but it doesn't handle errors.


```text
var data = JSON.parse_string(json_string) # Returns null if parsing failed.
```

**Note:** Both parse methods do not fully comply with the JSON specification:

- Trailing commas in arrays or objects are ignored, instead of causing a parser error.

- New line and tab characters are accepted in string literals, and are treated like their corresponding escape sequences `\n` and `\t`.

- Numbers are parsed using [String.to_float()](class_string.md) which is generally more lax than the JSON specification.

- Certain errors, such as invalid Unicode sequences, do not cause a parser error. Instead, the string is cleaned up and an error is logged to the console.



## Properties




```text
+-------------------------------+---------------------------------------+----------+
| :ref:`Variant<class_Variant>` | :ref:`data<class_JSON_property_data>` | ``null`` |
+-------------------------------+---------------------------------------+----------+
```




## Methods




```text
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`         | :ref:`from_native<class_JSON_method_from_native>`\ (\ variant\: :ref:`Variant<class_Variant>`, full_objects\: :ref:`bool<class_bool>` = false\ ) |static|                                                                                   |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_error_line<class_JSON_method_get_error_line>`\ (\ ) |const|                                                                                                                                                                       |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_error_message<class_JSON_method_get_error_message>`\ (\ ) |const|                                                                                                                                                                 |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_parsed_text<class_JSON_method_get_parsed_text>`\ (\ ) |const|                                                                                                                                                                     |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`parse<class_JSON_method_parse>`\ (\ json_text\: :ref:`String<class_String>`, keep_text\: :ref:`bool<class_bool>` = false\ )                                                                                                           |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`         | :ref:`parse_string<class_JSON_method_parse_string>`\ (\ json_string\: :ref:`String<class_String>`\ ) |static|                                                                                                                               |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`stringify<class_JSON_method_stringify>`\ (\ data\: :ref:`Variant<class_Variant>`, indent\: :ref:`String<class_String>` = "", sort_keys\: :ref:`bool<class_bool>` = true, full_precision\: :ref:`bool<class_bool>` = false\ ) |static| |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`         | :ref:`to_native<class_JSON_method_to_native>`\ (\ json\: :ref:`Variant<class_Variant>`, allow_objects\: :ref:`bool<class_bool>` = false\ ) |static|                                                                                         |
+---------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_data**\ (\ value\: [Variant](class_variant.md)\ )
- [Variant](class_variant.md) **get_data**\ (\ )

Contains the parsed JSON data in [Variant](class_variant.md) form.


----



## Method Descriptions





Converts a native engine type to a JSON-compliant value.

By default, objects are ignored for security reasons, unless `full_objects` is `true`.

You can convert a native value to a JSON string like this:


```text
func encode_data(value, full_objects = false):
    return JSON.stringify(JSON.from_native(value, full_objects))
```


----




Returns `0` if the last call to `parse()` was successful, or the line number where the parse failed.


----




Returns an empty string if the last call to `parse()` was successful, or the error message if it failed.


----




Return the text parsed by `parse()` (requires passing `keep_text` to `parse()`).


----




Attempts to parse the `json_text` provided.

Returns an [Error](class_@globalscope.md). If the parse was successful, it returns [@GlobalScope.OK](class_@globalscope.md) and the result can be retrieved using `data`. If unsuccessful, use `get_error_line()` and `get_error_message()` to identify the source of the failure.

Non-static variant of `parse_string()`, if you want custom error handling.

The optional `keep_text` argument instructs the parser to keep a copy of the original text. This text can be obtained later by using the `get_parsed_text()` function and is used when saving the resource (instead of generating new text from `data`).


----




Attempts to parse the `json_string` provided and returns the parsed data. Returns `null` if parse failed.


----




Converts a [Variant](class_variant.md) var to JSON text and returns the result. Useful for serializing data to store or send over the network.

**Note:** The JSON specification does not define integer or float types, but only a *number* type. Therefore, converting a Variant to JSON text will convert all numerical values to [float](class_float.md) types.

**Note:** If `full_precision` is `true`, when stringifying floats, the unreliable digits are stringified in addition to the reliable digits to guarantee exact decoding.

The `indent` parameter controls if and how something is indented; its contents will be used where there should be an indent in the output. Even spaces like `"   "` will work. `\t` and `\n` can also be used for a tab indent, or to make a newline for each indent respectively.

**Warning:** Non-finite numbers are not supported in JSON. Any occurrences of [@GDScript.INF](class_@gdscript.md) will be replaced with `1e99999`, and negative [@GDScript.INF](class_@gdscript.md) will be replaced with `-1e99999`, but they will be interpreted correctly as infinity by most JSON parsers. [@GDScript.NAN](class_@gdscript.md) will be replaced with `null`, and it will not be interpreted as NaN in JSON parsers. If you expect non-finite numbers, consider passing your data through `from_native()` first.

**Example output:**\ 


```text
## JSON.stringify(my_dictionary)
{"name":"my_dictionary","version":"1.0.0","entities":[{"name":"entity_0","value":"value_0"},{"name":"entity_1","value":"value_1"}]}

## JSON.stringify(my_dictionary, "\t")
{
    "name": "my_dictionary",
    "version": "1.0.0",
    "entities": [
        {
            "name": "entity_0",
            "value": "value_0"
        },
        {
            "name": "entity_1",
            "value": "value_1"
        }
    ]
}

## JSON.stringify(my_dictionary, "...")
{
..."name": "my_dictionary",
..."version": "1.0.0",
..."entities": [
......{
........."name": "entity_0",
........."value": "value_0"
......},
......{
........."name": "entity_1",
........."value": "value_1"
......}
...]
}
```


----




Converts a JSON-compliant value that was created with `from_native()` back to native engine types.

By default, objects are ignored for security reasons, unless `allow_objects` is `true`.

You can convert a JSON string back to a native value like this:


```text
func decode_data(string, allow_objects = false):
    return JSON.to_native(JSON.parse_string(string), allow_objects)
```

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Variant](class_variant.md) · [@GlobalScope](class_@globalscope.md) · [Dictionary](class_dictionary.md) · [Array](class_array.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [@GDScript](class_@gdscript.md)
