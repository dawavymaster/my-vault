---
title: ThreadPoolConfig — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ThreadPoolConfig.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ThreadPoolConfig.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ThreadPoolConfig

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ThreadPoolConfig.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Thread pooling scheme for the task scheduler.


Controls the thread pooling scheme used by [TaskScheduler](../classes/TaskScheduler.md). The selected
value determines how many worker threads the task scheduler allocates for
background work. [TaskScheduler.ThreadPoolConfig](../classes/TaskScheduler.md) defaults to `Auto`.

The `PerCore` variants scale the thread count with the number of physical CPU
cores reported by the operating system. The `Threads` variants use an absolute
count regardless of hardware. `Auto` lets the scheduler choose internally.


## Items

### Auto

Let task scheduler make a decision internally.


**Value:** 0

### Threads1

Utilize 1 worker thread, ignore the physical CPU core count.


**Value:** 1

### Threads2

Utilize 2 worker threads, ignore the physical CPU core count.


**Value:** 2

### Threads3

Utilize 3 worker threads, ignore the physical CPU core count.


**Value:** 3

### Threads4

Utilize 4 worker threads, ignore the physical CPU core count.


**Value:** 4

### Threads8

Utilize 8 worker threads, ignore the physical CPU core count.


**Value:** 8

### Threads16

Utilize 16 worker threads, ignore the physical CPU core count.


**Value:** 16

### PerCore1

Utilize 1 worker thread per available physical CPU core.


**Value:** 101

### PerCore2

Utilize 2 worker threads per available physical CPU core.


**Value:** 102

### PerCore3

Utilize 3 worker threads per available physical CPU core.


**Value:** 103

### PerCore4

Utilize 4 worker threads per available physical CPU core.


**Value:** 104

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
