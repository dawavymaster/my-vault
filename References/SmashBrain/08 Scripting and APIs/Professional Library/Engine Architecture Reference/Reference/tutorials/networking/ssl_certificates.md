---
title: "Godot 4.7 - TLS/SSL certificates"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/networking/ssl_certificates.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/networking/ssl_certificates.rst) · [Unmodified local source](../../../Source%20Files/tutorials/networking/ssl_certificates.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TLS/SSL certificates



## Introduction


It is often desired to use `TLS (Transport Layer Security)` connections (also
known as `SSL (Secure Sockets Layer)` connections) for communications
to avoid "man in the middle" attacks. Godot has a connection wrapper,
and add security around it. The [HTTPClient](../../classes/class_httpclient.md) and
this same wrapper.

Godot will try to use the TLS certificate bundle provided by the operating system,
but also includes the
[TLS certificate bundle from Mozilla](https://github.com/godotengine/godot/blob/master/thirdparty/certs/ca-certificates.crt)
as a fallback.

You can alternatively force your own certificate bundle in the Project Settings:


[Source figure: tls_certificates_project_setting.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/networking/img/tls_certificates_project_setting.webp)


   Setting the TLS certificate bundle override project setting

When set, this file *overrides* the operating system provided bundle by default.
This file should contain any number of public certificates in
[PEM format](https://en.wikipedia.org/wiki/Privacy-enhanced_Electronic_Mail).

There are two ways to obtain certificates:


## Obtain a certificate from a certificate authority


The main approach to getting a certificate is to use a certificate authority
(CA) such as [Let's Encrypt](https://letsencrypt.org/). This is a more
cumbersome process than a self-signed certificate, but it's more "official" and
ensures your identity is clearly represented. The resulting certificate is also
trusted by applications such as web browsers, unlike a self-signed certificate
which requires additional configuration on the client side before it's
considered trusted.

These certificates do not require any configuration on the client to work, since
Godot already bundles the Mozilla certificate bundle in the editor and exported
projects.


## Generate a self-signed certificate


For most use cases, it's recommended to go through certificate authority as the
process is free with certificate authorities such as Let's Encrypt. However, if
using a certificate authority is not an option, then you can generate a
self-signed certificate and tell the client to consider your self-signed
certificate as trusted.

To create a self-signed certificate, generate a private and public key pair and
add the public key (in PEM format) to the CRT file specified in the Project
Settings.


**Warning:** 


    The private key should **only** go to your server. The client must not have
    access to it: otherwise, the security of the certificate will be
    compromised.


**Warning:** 


    When specifying a self-signed certificate as TLS bundle in the project
    settings, normal domain name validation is enforced via the certificate

For development purposes Godot can generate self-signed certificates via
<class_Crypto_method_generate_self_signed_certificate>`.

Alternatively, OpenSSL has some documentation about [generating keys](https://raw.githubusercontent.com/openssl/openssl/master/doc/HOWTO/keys.txt)
and [certificates](https://raw.githubusercontent.com/openssl/openssl/master/doc/HOWTO/certificates.txt).

Related: [Networking hub](../../../Topic%20Hubs/Networking.md) · [Library index](../../../INDEX.md) · [StreamPeerTLS](../../classes/class_streampeertls.md) · [HTTPClient](../../classes/class_httpclient.md) · [HTTPRequest](../../classes/class_httprequest.md) · [TLSOptions](../../classes/class_tlsoptions.md) · [Crypto](../../classes/class_crypto.md)
