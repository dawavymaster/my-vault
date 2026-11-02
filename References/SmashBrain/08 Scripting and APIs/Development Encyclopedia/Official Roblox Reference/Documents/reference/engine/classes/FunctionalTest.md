---
title: FunctionalTest — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FunctionalTest.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FunctionalTest.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FunctionalTest

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FunctionalTest.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated container for automated test scripts; use [TestService](TestService.md)
instead.


A deprecated container for automated test scripts that delegates its
test-result methods to [TestService](TestService.md) and then signals test completion.
New scripts should use [TestService](TestService.md) directly.


**Inherits:** [Instance](Instance.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Memory Category:** Instances

## Properties

### FunctionalTest.Description

The description of the FunctionalTest.


The description of the FunctionalTest.


**Type:** string

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### FunctionalTest:Error

Prints a red failure message to the output and signals test completion.


Prints a red message to the output, prefixed by _"TestService: "_, then
signals test completion. Same behavior as [FunctionalTest:Failed()](FunctionalTest.md).


**Parameters**

- message (`string`): 

**Returns**

- result (`()`): 

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** None

**Thread Safety:** Unsafe

### FunctionalTest:Failed

Prints a red message to the output, prefixed by _"TestService: "_.


Prints a red message to the output, prefixed by _"TestService: "_.


**Parameters**

- message (`string`): 

**Returns**

- result (`()`): 

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** None

**Thread Safety:** Unsafe

### FunctionalTest:Pass

Records a successful test result and signals test completion.


Records a successful test result and signals test completion. Same
behavior as [FunctionalTest:Passed()](FunctionalTest.md).


**Parameters**

- message (`string`): 

**Returns**

- result (`()`): 

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** None

**Thread Safety:** Unsafe

### FunctionalTest:Passed

Records a successful test result and signals test completion.


Records a successful test result and signals test completion. Same
behavior as [FunctionalTest:Pass()](FunctionalTest.md).


**Parameters**

- message (`string`): 

**Returns**

- result (`()`): 

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** None

**Thread Safety:** Unsafe

### FunctionalTest:Warn

Prints if a condition is true, otherwise prints a warning.


Prints if a condition is true, otherwise prints a warning.


**Code Samples:** ["FunctionalTest-Warn1"]

**Parameters**

- message (`string`): 

**Returns**

- result (`()`): 

**Deprecation Message:** FunctionalTest has been deprecated, developers are advised to use
`Class.TestService` instead.


**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#functionaltest) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
