---
title: "Godot 4.7 - UPNPDevice"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_upnpdevice.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_upnpdevice.rst) · [Unmodified local source](../../Source%20Files/classes/class_upnpdevice.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# UPNPDevice


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Universal Plug and Play (UPnP) device.



## Description


Universal Plug and Play (UPnP) device. See [UPNP](class_upnp.md) for UPnP discovery and utility functions. Provides low-level access to UPNP control commands. Allows to manage port mappings (port forwarding) and to query network information of the device (like local and external IP address and status). Note that methods on this class are synchronous and block the calling thread.



## Properties




```text
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                 | :ref:`description_url<class_UPNPDevice_property_description_url>`   | ``""`` |
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                 | :ref:`igd_control_url<class_UPNPDevice_property_igd_control_url>`   | ``""`` |
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                 | :ref:`igd_our_addr<class_UPNPDevice_property_igd_our_addr>`         | ``""`` |
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                 | :ref:`igd_service_type<class_UPNPDevice_property_igd_service_type>` | ``""`` |
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`IGDStatus<enum_UPNPDevice_IGDStatus>` | :ref:`igd_status<class_UPNPDevice_property_igd_status>`             | ``9``  |
+---------------------------------------------+---------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                 | :ref:`service_type<class_UPNPDevice_property_service_type>`         | ``""`` |
+---------------------------------------------+---------------------------------------------------------------------+--------+
```




## Methods




```text
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`add_port_mapping<class_UPNPDevice_method_add_port_mapping>`\ (\ port\: :ref:`int<class_int>`, port_internal\: :ref:`int<class_int>` = 0, desc\: :ref:`String<class_String>` = "", proto\: :ref:`String<class_String>` = "UDP", duration\: :ref:`int<class_int>` = 0\ ) |const| |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`delete_port_mapping<class_UPNPDevice_method_delete_port_mapping>`\ (\ port\: :ref:`int<class_int>`, proto\: :ref:`String<class_String>` = "UDP"\ ) |const|                                                                                                                     |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`is_valid_gateway<class_UPNPDevice_method_is_valid_gateway>`\ (\ ) |const|                                                                                                                                                                                                      |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`query_external_address<class_UPNPDevice_method_query_external_address>`\ (\ ) |const|                                                                                                                                                                                          |
+-----------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **IGDStatus**: `🔗`




OK.




HTTP error.




Empty HTTP response.




**Deprecated:** This value is no longer used.

Returned response contained no URLs.




Not a valid IGD.




Disconnected.




Unknown device.




Invalid control.




**Deprecated:** This value is no longer used.

Memory allocation error.




Unknown error.


----



## Property Descriptions






- |void| **set_description_url**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_description_url**\ (\ )

URL to the device description.


----





- |void| **set_igd_control_url**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_igd_control_url**\ (\ )

IDG control URL.


----





- |void| **set_igd_our_addr**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_igd_our_addr**\ (\ )

Address of the local machine in the network connecting it to this **UPNPDevice**.


----





- |void| **set_igd_service_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_igd_service_type**\ (\ )

IGD service type.


----





- |void| **set_igd_status**\ (\ value\: `IGDStatus`\ )
- `IGDStatus` **get_igd_status**\ (\ )

IGD status.


----





- |void| **set_service_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_service_type**\ (\ )

Service type.


----



## Method Descriptions





Adds a port mapping to forward the given external port on this **UPNPDevice** for the given protocol to the local machine. See [UPNP.add_port_mapping()](class_upnp.md).


----




Deletes the port mapping identified by the given port and protocol combination on this device. See [UPNP.delete_port_mapping()](class_upnp.md).


----




Returns `true` if this is a valid IGD (InternetGatewayDevice) which potentially supports port forwarding.


----




Returns the external IP address of this **UPNPDevice** or an empty string.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [UPNP](class_upnp.md) · [String](class_string.md) · [int](class_int.md) · [bool](class_bool.md)
