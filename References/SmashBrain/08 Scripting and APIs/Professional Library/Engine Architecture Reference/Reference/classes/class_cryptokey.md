---
title: "Godot 4.7 - CryptoKey"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cryptokey.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cryptokey.rst) · [Unmodified local source](../../Source%20Files/classes/class_cryptokey.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CryptoKey


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A cryptographic key (RSA or elliptic-curve).



## Description


The CryptoKey class represents a cryptographic key. Keys can be loaded and saved like any other [Resource](class_resource.md).

They can be used to generate a self-signed [X509Certificate](https://docs.godotengine.org/en/4.7/classes/class_x509certificate.html) via [Crypto.generate_self_signed_certificate()](class_crypto.md) and as private key in [StreamPeerTLS.accept_stream()](class_streampeertls.md) along with the appropriate certificate.



## Tutorials


- [SSL certificates](../tutorials/networking/ssl_certificates.md)



## Methods




```text
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_public_only<class_CryptoKey_method_is_public_only>`\ (\ ) |const|                                                                                      |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`load<class_CryptoKey_method_load>`\ (\ path\: :ref:`String<class_String>`, public_only\: :ref:`bool<class_bool>` = false\ )                               |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`load_from_string<class_CryptoKey_method_load_from_string>`\ (\ string_key\: :ref:`String<class_String>`, public_only\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`save<class_CryptoKey_method_save>`\ (\ path\: :ref:`String<class_String>`, public_only\: :ref:`bool<class_bool>` = false\ )                               |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`save_to_string<class_CryptoKey_method_save_to_string>`\ (\ public_only\: :ref:`bool<class_bool>` = false\ )                                               |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns `true` if this CryptoKey only has the public part, and not the private one.


----




Loads a key from `path`. If `public_only` is `true`, only the public key will be loaded.

**Note:** `path` should be a "\*.pub" file if `public_only` is `true`, a "\*.key" file otherwise.


----




Loads a key from the given `string_key`. If `public_only` is `true`, only the public key will be loaded.


----




Saves a key to the given `path`. If `public_only` is `true`, only the public key will be saved.

**Note:** `path` should be a "\*.pub" file if `public_only` is `true`, a "\*.key" file otherwise.


----




Returns a string containing the key in PEM format. If `public_only` is `true`, only the public key will be included.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Crypto](class_crypto.md) · [StreamPeerTLS](class_streampeertls.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [TLS/SSL certificates](../tutorials/networking/ssl_certificates.md)
