---
title: OpenAPI document — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/reference/openapi.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/reference/openapi.md
license: CC-BY-4.0 prose; MIT code samples
---

# OpenAPI document

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/reference/openapi.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Roblox publishes an [OpenAPI 3.0.4 document](https://spec.openapis.org/oas/v3.0.4) (formerly known as a Swagger file) that contains **all** of the Roblox Cloud APIs. You can find this file, `openapi.json`, in the open source [creator-docs](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/cloud) repository.

You can use OpenAPI documents with tools like the [Swagger Editor](https://editor.swagger.io/) and [Postman](https://www.postman.com/) to test calls and help streamline development. Tools like [OpenAPI Generator](https://github.com/OpenAPITools/openapi-generator) can also generate client libraries for your preferred programming languages.



This document is still under active development and may contain issues. Report a bug if you notice inaccurate information.



<a href="https://create.roblox.com/docs/cloud/openapi.json">
  <Button variant="contained">Download openapi.json here</Button>
</a>


### Vendor extensions

Roblox uses [specification extensions](https://spec.openapis.org/oas/v3.0.4#specification-extensions) to extend the OpenAPI specification. These extensions represent information that the specification doesn't capture by default. Extensions may appear throughout the file where allowed by the OpenAPI specification.

The majority of these specification extensions are experimental. The extensions used are subject to change without notice in favor of fields found within the official OpenAPI specification.

| Extension                     | Location         | Description                                                                                                                            |
| ----------------------------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `x-roblox-extensions-version` | OpenAPI object   | A version string, using semantic versioning, that represents the versions of the extensions specified here and other common structures |
| `x-roblox-stability`          | Operation object | A string that represents an operation's stability level.                                                                               |
| `x-roblox-deprecated`         | Operation object | An object that provides additional information related to an endpoint's deprecation status.                                            |
| `x-roblox-alternatives`       | Operation object | An object that provides additional information related to an endpoint's alternatives.                                                  |
| `x-roblox-rate-limits`        | Operation object | An object that provides rate limiting information for an endpoint.                                                                     |
| `x-roblox-scopes`             | Operation object | An object that provides the list of required, conditional, and optional scopes that are associated with an endpoint.                   |
| `x-roblox-engine-usability`   | Operation object | An object indicating the endpoint's usability with the Roblox engine.                                                                  |

Related: [Subject index](../../../Indexes/cloud.md) · [Reference home](../../../INDEX.md)
