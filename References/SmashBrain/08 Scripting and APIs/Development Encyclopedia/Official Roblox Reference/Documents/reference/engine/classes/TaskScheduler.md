---
title: TaskScheduler — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TaskScheduler.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TaskScheduler.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TaskScheduler

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TaskScheduler.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Collection of settings for the _Task Scheduler_ feature.


TaskScheduler is a read-only settings class responsible for the Task Scheduler
feature. Can be found in Roblox Studio's settings with the name _Task
Scheduler_.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### TaskScheduler.SchedulerDutyCycle

The average time divided by the average interval of the duty cycle.


The average time divided by the average interval of the duty cycle.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### TaskScheduler.SchedulerRate

The current average rate of the task scheduler.


The current average rate of the task scheduler.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### TaskScheduler.ThreadPoolConfig

The specified thread pooling configuration for the task scheduler.


The specified thread pooling configuration for the task scheduler.


**Type:** ThreadPoolConfig

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Configuration

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### TaskScheduler.ThreadPoolSize

The current size of the thread pool.


The current size of the thread pool.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
