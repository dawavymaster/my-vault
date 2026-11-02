---
title: VideoError — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VideoError.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoError.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoError

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VideoError.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the result of a video operation in the engine's video subsystem.


`VideoError` represents the outcome of video operations performed by the
engine. Values are surfaced through video-related callbacks and APIs to
describe why an operation succeeded or failed.


## Items

### Ok

The video operation completed successfully without error.


**Value:** 0

### Eof

The end of the video stream or file has been reached.


**Value:** 1

### EAgain

No data is available at this moment; the caller should retry the
operation.


**Value:** 2

### BadParameter

An invalid or out-of-range parameter was supplied to the video operation.


**Value:** 3

### AllocFailed

A memory allocation required for the video operation failed.


**Value:** 4

### CodecInitFailed

The video codec failed to initialize.


**Value:** 5

### CodecCloseFailed

The video codec failed to shut down cleanly.


**Value:** 6

### DecodeFailed

The video decoder failed to decode a frame from the stream.


**Value:** 7

### ParsingFailed

Parsing the video stream or container format failed.


**Value:** 8

### Unsupported

The requested video operation or format is not supported on this platform.


**Value:** 9

### Generic

A generic or unclassified error occurred in the video subsystem.


**Value:** 10

### DownloadFailed

The video asset could not be downloaded.


**Value:** 11

### StreamNotFound

The requested video stream could not be found.


**Value:** 12

### EncodeFailed

The video encoder failed to encode a frame.


**Value:** 13

### CreateFailed

Creating a required video resource or object failed.


**Value:** 14

### NoPermission

The video operation was denied because the required permission, such as
camera access, has not been granted.


**Value:** 15

### NoService

The required video service is unavailable on this device or platform.


**Value:** 16

### ReleaseFailed

Releasing a video resource failed.


**Value:** 17

### Unknown

An unknown or unrecognized error occurred; this value covers errors that
have no specific classification in this enum.


**Value:** 18

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
