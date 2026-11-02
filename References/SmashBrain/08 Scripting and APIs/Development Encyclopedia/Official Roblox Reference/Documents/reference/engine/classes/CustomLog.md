---
title: CustomLog — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CustomLog.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomLog.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CustomLog

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomLog.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Internal-only instance that writes text to a file in the engine's logs
directory.


Internal-only (`InternalTest` security); not available to ordinary experience
scripts. [CustomLog](CustomLog.md) writes text to a file in the engine's logs
directory: [CustomLog:Open()](CustomLog.md) creates a file named after the instance's
[Instance.Name](Instance.md) (with a `.log` extension),
[CustomLog:WriteAppend()](CustomLog.md) appends text, and [CustomLog:Close()](CustomLog.md)
closes the file handle. The instance cannot be parented to or contain other
instances.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Methods

### CustomLog:Close

Closes the open log file.


Closes the file handle previously opened by [CustomLog:Open()](CustomLog.md).
Closing an already-closed log has no effect.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["InternalTest"]

### CustomLog:GetLogPath

Returns the full filesystem path of the log file.


Returns the full filesystem path of the log file targeted by
[CustomLog:Open()](CustomLog.md). The path is set when [CustomLog:Open()](CustomLog.md) is
called and is derived from the instance's [Instance.Name](Instance.md); it is
empty before the log has been opened.


**Returns**

- result (`string`): The absolute filesystem path of the log file.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["InternalTest"]

### CustomLog:Open

Opens the log file for writing, creating or truncating it.


Opens a file named after the instance's [Instance.Name](Instance.md) (with a
`.log` extension) in the engine's logs directory, truncating any existing
contents so that writing starts from an empty file.

This method throws a runtime error if the log is already open, if
[Instance.Name](Instance.md) is empty, if the name resolves to a path outside the
logs directory, or if the file otherwise fails to open.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["InternalTest"]

### CustomLog:WriteAppend

Appends a string to the open log file.


Writes `append` to the end of the open log file. The text is written
verbatim, without adding a trailing newline.

This method throws a runtime error if the log is not open (call
[CustomLog:Open()](CustomLog.md) first) or if the write fails.


**Parameters**

- append (`string`): The text to append to the log file.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["InternalTest"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#customlog) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
