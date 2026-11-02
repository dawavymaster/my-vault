---
title: StopWatchReporter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StopWatchReporter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StopWatchReporter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StopWatchReporter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StopWatchReporter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that times named tasks and reports their durations, classified by
device platform and country code. Not available to creator scripts.


Not available to creator scripts. [StopWatchReporter](StopWatchReporter.md) is used by the
Roblox app to measure the duration of logic flows. Each measurement is
classified by device platform and country code.

The service groups timing measurements into named reports. Starting a task
begins timing a named task within a report and returns an integer task ID;
finishing a task stops that task's timer; and sending a report finalizes it,
submitting the elapsed time of each finished task and preventing any further
tasks from being added to that report.

Timing is only collected on the Android and iOS clients; on other platforms
these methods do nothing and starting a task returns `-1`.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
