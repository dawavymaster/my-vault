---
title: "Godot 4.7 - Script"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_script.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_script.rst) · [Unmodified local source](../../Source%20Files/classes/class_script.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Script


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [CSharpScript](https://docs.godotengine.org/en/4.7/classes/class_csharpscript.html), [GDScript](https://docs.godotengine.org/en/4.7/classes/class_gdscript.html), [ScriptExtension](class_scriptextension.md)

A class stored as a resource.



## Description


A class stored as a resource. A script extends the functionality of all objects that instantiate it.

This is the base class for all scripts and should not be used directly. Trying to create a new script with this class will result in an error.

The `new` method of a script subclass creates a new instance. [Object.set_script()](class_object.md) extends an existing object, if that object's class matches one of the script's base classes.



## Tutorials


- [Scripting documentation index](https://docs.godotengine.org/en/4.7/tutorials/scripting/index.html)



## Properties




```text
+-----------------------------+-------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`source_code<class_Script_property_source_code>` |
+-----------------------------+-------------------------------------------------------+
```




## Methods




```text
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`can_instantiate<class_Script_method_can_instantiate>`\ (\ ) |const|                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Script<class_Script>`                                      | :ref:`get_base_script<class_Script_method_get_base_script>`\ (\ ) |const|                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                              | :ref:`get_global_name<class_Script_method_get_global_name>`\ (\ ) |const|                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                              | :ref:`get_instance_base_type<class_Script_method_get_instance_base_type>`\ (\ ) |const|                                                 |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                    | :ref:`get_property_default_value<class_Script_method_get_property_default_value>`\ (\ property\: :ref:`StringName<class_StringName>`\ ) |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                    | :ref:`get_rpc_config<class_Script_method_get_rpc_config>`\ (\ ) |const|                                                                 |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`get_script_constant_map<class_Script_method_get_script_constant_map>`\ (\ )                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_script_method_list<class_Script_method_get_script_method_list>`\ (\ )                                                         |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_script_property_list<class_Script_method_get_script_property_list>`\ (\ )                                                     |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_script_signal_list<class_Script_method_get_script_signal_list>`\ (\ )                                                         |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_script_method<class_Script_method_has_script_method>`\ (\ method_name\: :ref:`StringName<class_StringName>`\ ) |const|        |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_script_signal<class_Script_method_has_script_signal>`\ (\ signal_name\: :ref:`StringName<class_StringName>`\ ) |const|        |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_source_code<class_Script_method_has_source_code>`\ (\ ) |const|                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`instance_has<class_Script_method_instance_has>`\ (\ base_object\: :ref:`Object<class_Object>`\ ) |const|                          |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_abstract<class_Script_method_is_abstract>`\ (\ ) |const|                                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_tool<class_Script_method_is_tool>`\ (\ ) |const|                                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                            | :ref:`reload<class_Script_method_reload>`\ (\ keep_state\: :ref:`bool<class_bool>` = false\ )                                           |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_source_code**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_source_code**\ (\ )

The script source code or an empty string if source code is not available. When set, does not reload the class implementation automatically.


----



## Method Descriptions





Returns `true` if the script can be instantiated.


----




Returns the script directly inherited by this script.


----




Returns the class name associated with the script, if there is one. Returns an empty string otherwise.

To give the script a global name, you can use the `class_name` keyword in GDScript and the `[GlobalClass]` attribute in C#.




```gdscript
class_name MyNode
extends Node
```


```csharp
using Godot;

[GlobalClass]
public partial class MyNode : Node
{
}
```


----




Returns the script's base type.


----




Returns the default value of the specified property.


----




Returns a [Dictionary](class_dictionary.md) mapping method names to their RPC configuration defined by this script.


----




Returns a dictionary containing constant names and their values.


----




Returns the list of methods in this **Script**.

**Note:** The dictionaries returned by this method are formatted identically to those returned by [Object.get_method_list()](class_object.md).


----




Returns the list of properties in this **Script**.

**Note:** The dictionaries returned by this method are formatted identically to those returned by [Object.get_property_list()](class_object.md).


----




Returns the list of signals defined in this **Script**.

**Note:** The dictionaries returned by this method are formatted identically to those returned by [Object.get_signal_list()](class_object.md).


----




Returns `true` if the script, or a base class, defines a method with the given name.


----




Returns `true` if the script, or a base class, defines a signal with the given name.


----




Returns `true` if the script contains non-empty source code.

**Note:** If a script does not have source code, this does not mean that it is invalid or unusable. For example, a [GDScript](https://docs.godotengine.org/en/4.7/classes/class_gdscript.html) that was exported with binary tokenization has no source code, but still behaves as expected and could be instantiated. This can be checked with `can_instantiate()`.


----




**Deprecated:** Compare this script with [Object.get_script()](class_object.md) instead.

Returns `true` if `base_object` is an instance of this script.


----




Returns `true` if the script is an abstract script. An abstract script does not have a constructor and cannot be instantiated.


----




Returns `true` if the script is a tool script. A tool script can run in the editor.


----




Reloads the script's class implementation. Returns an error code.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ScriptExtension](class_scriptextension.md) · [String](class_string.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [Variant](class_variant.md) · [Dictionary](class_dictionary.md) · [Array](class_array.md) · [@GlobalScope](class_@globalscope.md)
