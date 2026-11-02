---
title: MLSession — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MLSession.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLSession.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MLSession

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLSession.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A machine-learning inference session that wraps a single loaded model and runs
it through [MLSession:ForwardAsync()](MLSession.md).


An `MLSession` wraps a single loaded neural-network model and runs inference
on it. You don't construct a session directly; instead,
[MLService:CreateSessionAsync()](MLService.md) loads a model bundle for a given asset
and returns a ready-to-use session. Call
[ForwardAsync()](MLSession.md) on that session to run the
model's forward pass on your input data and receive its output.


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MLSession:ForwardAsync

Runs the session's model on the given input and asynchronously returns the
model's output.


Runs inference for the session's loaded model.

If the model declares a dynamic output dimension, the call errors. Calling
this method on a session with no valid loaded model also errors.


**Parameters**

- data (`Dictionary`): A dictionary mapping each of the model's input names to that input's
tensor, given as a nested array of numbers matching the input's shape.


**Returns**

- result (`Dictionary`): A dictionary mapping each of the model's output names to that output's
tensor, given as a nested array of numbers matching the output's
shape.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#mlsession) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
