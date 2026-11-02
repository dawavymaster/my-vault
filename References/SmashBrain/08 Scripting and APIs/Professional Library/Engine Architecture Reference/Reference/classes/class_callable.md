---
title: "Godot 4.7 - Callable"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_callable.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_callable.rst) · [Unmodified local source](../../Source%20Files/classes/class_callable.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Callable


A built-in type representing a method or a standalone function.



## Description


**Callable** is a built-in [Variant](class_variant.md) type that represents a function. It can either be a method within an [Object](class_object.md) instance, or a custom callable used for different purposes (see `is_custom()`). Like all [Variant](class_variant.md) types, it can be stored in variables and passed to other functions. It is most commonly used for signal callbacks.




```gdscript
func print_args(arg1, arg2, arg3 = ""):
    prints(arg1, arg2, arg3)

func test():
    var callable = Callable(self, "print_args")
    callable.call("hello", "world")  # Prints "hello world ".
    callable.call(Vector2.UP, 42, callable)  # Prints "(0.0, -1.0) 42 Node(node.gd)::print_args"
    callable.call("invalid")  # Invalid call, should have at least 2 arguments.
```


```csharp
// Default parameter values are not supported.
public void PrintArgs(Variant arg1, Variant arg2, Variant arg3 = default)
{
    GD.PrintS(arg1, arg2, arg3);
}

public void Test()
{
    // Invalid calls fail silently.
    Callable callable = new Callable(this, MethodName.PrintArgs);
    callable.Call("hello", "world"); // Default parameter values are not supported, should have 3 arguments.
    callable.Call(Vector2.Up, 42, callable); // Prints "(0, -1) 42 Node(Node.cs)::PrintArgs"
    callable.Call("invalid"); // Invalid call, should have 3 arguments.
}
```

In GDScript, it's possible to create lambda functions within a method. Lambda functions are custom callables that are not associated with an [Object](class_object.md) instance. Optionally, lambda functions can also be named. The name will be displayed in the debugger, or when calling `get_method()`.


```text
func _init():
    var my_lambda = func (message):
        print(message)

    # Prints "Hello everyone!"
    my_lambda.call("Hello everyone!")

    # Prints "Attack!", when the button_pressed signal is emitted.
    button_pressed.connect(func(): print("Attack!"))
```

In GDScript, you can access methods and global functions as **Callable**\ s:


```text
tween.tween_callback(node.queue_free)  # Object methods.
tween.tween_callback(array.clear)  # Methods of built-in types.
tween.tween_callback(print.bind("Test"))  # Global functions.
```

**Note:** [Dictionary](class_dictionary.md) does not support the above due to ambiguity with keys.


```text
var dictionary = { "hello": "world" }

# This will not work, `clear` is treated as a key.
tween.tween_callback(dictionary.clear)

# This will work.
tween.tween_callback(Callable.create(dictionary, "clear"))
```

**Note:** In a boolean context, a callable will evaluate to `false` if it's null (see `is_null()`). Otherwise, a callable will always evaluate to `true`.


**Note:** 


	There are notable differences when using this API with C#. See [doc_c_sharp_differences](../tutorials/scripting/c_sharp/c_sharp_differences.md) for more information.



## Constructors




```text
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>` | :ref:`Callable<class_Callable_constructor_Callable>`\ (\ )                                                                                     |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>` | :ref:`Callable<class_Callable_constructor_Callable>`\ (\ from\: :ref:`Callable<class_Callable>`\ )                                             |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>` | :ref:`Callable<class_Callable_constructor_Callable>`\ (\ object\: :ref:`Object<class_Object>`, method\: :ref:`StringName<class_StringName>`\ ) |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>`     | :ref:`bind<class_Callable_method_bind>`\ (\ ...\ ) |vararg| |const|                                                                               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>`     | :ref:`bindv<class_Callable_method_bindv>`\ (\ arguments\: :ref:`Array<class_Array>`\ )                                                            |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`       | :ref:`call<class_Callable_method_call>`\ (\ ...\ ) |vararg| |const|                                                                               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`call_deferred<class_Callable_method_call_deferred>`\ (\ ...\ ) |vararg| |const|                                                             |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`       | :ref:`callv<class_Callable_method_callv>`\ (\ arguments\: :ref:`Array<class_Array>`\ ) |const|                                                    |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>`     | :ref:`create<class_Callable_method_create>`\ (\ variant\: :ref:`Variant<class_Variant>`, method\: :ref:`StringName<class_StringName>`\ ) |static| |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`get_argument_count<class_Callable_method_get_argument_count>`\ (\ ) |const|                                                                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`           | :ref:`get_bound_arguments<class_Callable_method_get_bound_arguments>`\ (\ ) |const|                                                               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`get_bound_arguments_count<class_Callable_method_get_bound_arguments_count>`\ (\ ) |const|                                                   |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>` | :ref:`get_method<class_Callable_method_get_method>`\ (\ ) |const|                                                                                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`         | :ref:`get_object<class_Callable_method_get_object>`\ (\ ) |const|                                                                                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`get_object_id<class_Callable_method_get_object_id>`\ (\ ) |const|                                                                           |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`get_unbound_arguments_count<class_Callable_method_get_unbound_arguments_count>`\ (\ ) |const|                                               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`hash<class_Callable_method_hash>`\ (\ ) |const|                                                                                             |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_custom<class_Callable_method_is_custom>`\ (\ ) |const|                                                                                   |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_null<class_Callable_method_is_null>`\ (\ ) |const|                                                                                       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_standard<class_Callable_method_is_standard>`\ (\ ) |const|                                                                               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_valid<class_Callable_method_is_valid>`\ (\ ) |const|                                                                                     |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`rpc<class_Callable_method_rpc>`\ (\ ...\ ) |vararg| |const|                                                                                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`rpc_id<class_Callable_method_rpc_id>`\ (\ peer_id\: :ref:`int<class_int>`, ...\ ) |vararg| |const|                                          |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Callable<class_Callable>`     | :ref:`unbind<class_Callable_method_unbind>`\ (\ argcount\: :ref:`int<class_int>`\ ) |const|                                                       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Operators




```text
+-------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator !=<class_Callable_operator_neq_Callable>`\ (\ right\: :ref:`Callable<class_Callable>`\ ) |
+-------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator ==<class_Callable_operator_eq_Callable>`\ (\ right\: :ref:`Callable<class_Callable>`\ )  |
+-------------------------+---------------------------------------------------------------------------------------------------------+
```



----



## Constructor Descriptions





Constructs an empty **Callable**, with no object nor method bound.


----



Constructs a **Callable** as a copy of the given **Callable**.


----



Creates a new **Callable** for the method named `method` in the specified `object`.

**Note:** For methods of built-in [Variant](class_variant.md) types, use `create()` instead.


----



## Method Descriptions





Returns a copy of this **Callable** with one or more arguments bound. When called, the bound arguments are passed *after* the arguments supplied by `call()`. See also `unbind()`.

**Note:** When this method is chained with other similar methods, the order in which the argument list is modified is read from right to left.


----




Returns a copy of this **Callable** with one or more arguments bound, reading them from an array. When called, the bound arguments are passed *after* the arguments supplied by `call()`. See also `unbind()`.

**Note:** When this method is chained with other similar methods, the order in which the argument list is modified is read from right to left.


----




Calls the method represented by this **Callable**. Arguments can be passed and should match the method's signature.


----



|void| **call_deferred**\ (\ ...\ ) |vararg| |const| `🔗`

Calls the method represented by this **Callable** in deferred mode, i.e. at the end of the current frame. Arguments can be passed and should match the method's signature.




```gdscript
func _ready():
    grab_focus.call_deferred()
```


```csharp
public override void _Ready()
{
    Callable.From(GrabFocus).CallDeferred();
}
```

**Note:** Deferred calls are processed at idle time. Idle time happens mainly at the end of process and physics frames. In it, deferred calls will be run until there are none left, which means you can defer calls from other deferred calls and they'll still be run in the current idle time cycle. This means you should not call a method deferred from itself (or from a method called by it), as this causes infinite recursion the same way as if you had called the method directly.

See also [Object.call_deferred()](class_object.md).


----




Calls the method represented by this **Callable**. Unlike `call()`, this method expects all arguments to be contained inside the `arguments` [Array](class_array.md).


----




Creates a new **Callable** for the method named `method` in the specified `variant`. To represent a method of a built-in [Variant](class_variant.md) type, a custom callable is used (see `is_custom()`). If `variant` is [Object](class_object.md), then a standard callable will be created instead.

**Note:** This method is always necessary for the [Dictionary](class_dictionary.md) type, as property syntax is used to access its entries. You may also use this method when `variant`'s type is not known in advance (for polymorphism).


----




Returns the total number of arguments this **Callable** should take, including optional arguments. This means that any arguments bound with `bind()` are *subtracted* from the result, and any arguments unbound with `unbind()` are *added* to the result.


----




Returns the array of arguments bound via successive `bind()` or `unbind()` calls. These arguments will be added *after* the arguments passed to the call, from which `get_unbound_arguments_count()` arguments on the right have been previously excluded.


```text
func get_effective_arguments(callable, call_args):
    assert(call_args.size() - callable.get_unbound_arguments_count() >= 0)
    var result = call_args.slice(0, call_args.size() - callable.get_unbound_arguments_count())
    result.append_array(callable.get_bound_arguments())
    return result
```


----




Returns the total amount of arguments bound via successive `bind()` or `unbind()` calls. This is the same as the size of the array returned by `get_bound_arguments()`. See `get_bound_arguments()` for details.

**Note:** The `get_bound_arguments_count()` and `get_unbound_arguments_count()` methods can both return positive values.


----




Returns the name of the method represented by this **Callable**. If the callable is a GDScript lambda function, returns the function's name or `"<anonymous lambda>"`.


----




Returns the object on which this **Callable** is called.


----




Returns the ID of this **Callable**'s object (see [Object.get_instance_id()](class_object.md)).


----




Returns the total amount of arguments unbound via successive `bind()` or `unbind()` calls. See `get_bound_arguments()` for details.

**Note:** The `get_bound_arguments_count()` and `get_unbound_arguments_count()` methods can both return positive values.


----




Returns the 32-bit hash value of this **Callable**'s object.

**Note:** **Callable**\ s with equal content will always produce identical hash values. However, the reverse is not true. Returning identical hash values does *not* imply the callables are equal, because different callables can have identical hash values due to hash collisions. The engine uses a 32-bit hash algorithm for `hash()`.


----




Returns `true` if this **Callable** is a custom callable. Custom callables are used:

- for binding/unbinding arguments (see `bind()` and `unbind()`);

- for representing methods of built-in [Variant](class_variant.md) types (see `create()`);

- for representing global, lambda, and RPC functions in GDScript;

- for other purposes in the core, GDExtension, and C#.


----




Returns `true` if this **Callable** has no target to call the method on. Equivalent to `callable == Callable()`.

**Note:** This is *not* the same as `not is_valid()` and using `not is_null()` will *not* guarantee that this callable can be called. Use `is_valid()` instead.


----




Returns `true` if this **Callable** is a standard callable. This method is the opposite of `is_custom()`. Returns `false` if this callable is a lambda function.


----




Returns `true` if the callable's object exists and has a valid method name assigned, or is a custom callable.


----



|void| **rpc**\ (\ ...\ ) |vararg| |const| `🔗`

Perform an RPC (Remote Procedure Call) on all connected peers. This is used for multiplayer and is normally not available, unless the function being called has been marked as *RPC* (using [@GDScript.@rpc](class_@gdscript.md) or [Node.rpc_config()](class_node.md)). Calling this method on unsupported functions will result in an error. See [Node.rpc()](class_node.md).


----



|void| **rpc_id**\ (\ peer_id\: [int](class_int.md), ...\ ) |vararg| |const| `🔗`

Perform an RPC (Remote Procedure Call) on a specific peer ID (see multiplayer documentation for reference). This is used for multiplayer and is normally not available unless the function being called has been marked as *RPC* (using [@GDScript.@rpc](class_@gdscript.md) or [Node.rpc_config()](class_node.md)). Calling this method on unsupported functions will result in an error. See [Node.rpc_id()](class_node.md).


----




Returns a copy of this **Callable** with a number of arguments unbound. In other words, when the new callable is called the last few arguments supplied by the user are ignored, according to `argcount`. The remaining arguments are passed to the callable. This allows to use the original callable in a context that attempts to pass more arguments than this callable can handle, e.g. a signal with a fixed number of arguments. See also `bind()`.

**Note:** When this method is chained with other similar methods, the order in which the argument list is modified is read from right to left.


```text
func _ready():
    foo.unbind(1).call(1, 2) # Calls foo(1).
    foo.bind(3, 4).unbind(1).call(1, 2) # Calls foo(1, 3, 4), note that it does not change the arguments from bind.
```


----



## Operator Descriptions





Returns `true` if both **Callable**\ s invoke different targets.


----




Returns `true` if both **Callable**\ s invoke the same custom target.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Variant](class_variant.md) · [Object](class_object.md) · [Dictionary](class_dictionary.md) · [C# API differences to GDScript](../tutorials/scripting/c_sharp/c_sharp_differences.md) · [StringName](class_stringname.md) · [Array](class_array.md) · [int](class_int.md) · [bool](class_bool.md) · [@GDScript](class_@gdscript.md) · [Node](class_node.md)
