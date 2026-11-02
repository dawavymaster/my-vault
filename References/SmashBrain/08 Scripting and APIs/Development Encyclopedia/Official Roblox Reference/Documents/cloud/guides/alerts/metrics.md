---
title: Supported alert metrics and dimensions — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/guides/alerts/metrics.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/alerts/metrics.md
license: CC-BY-4.0 prose; MIT code samples
---

# Supported alert metrics and dimensions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/alerts/metrics.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Analytics alerts support the following metrics and dimensions. All values are case-sensitive. These same supported metrics and dimensions apply whether you use the [Alerts](../../../production/analytics/alerts.md) dashboard or the [API](index.md).

## Supported metrics

### Alert

| Name                                          | Metric                                                                                                                                                                                                                                                                                       | Supported dimensions                                                                                                                                                                                                                            |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Client CPU time                               | <code>ClientCpuTimeAvg</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                               | <ul><li><code>ClientCpuTimeCategory</code></li><li><code>ClientCpuTimeSubCategory</code></li><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul> |
| Client crash count                            | <code>ClientCrashCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                               | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Client crash rate                             | <code>ClientCrashRate15m</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                             | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Client frame rate                             | <code>ClientFpsAvg</code>
<code>ClientFpsP10</code>
<code>ClientFpsP50</code>
<code>ClientFpsP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                         | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Client memory usage                           | <code>ClientMemoryUsageAvg</code>
<code>ClientMemoryUsageP10</code>
<code>ClientMemoryUsageP50</code>
<code>ClientMemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                         | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Client memory usage percentage                | <code>ClientMemoryUsagePercentageAvg</code>
<code>ClientMemoryUsagePercentageP10</code>
<code>ClientMemoryUsagePercentageP50</code>
<code>ClientMemoryUsagePercentageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Cross-server messaging fanout ratio           | <code>CsmFanoutRatio</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                                 |                                                                                                                                                                                                                                                 |
| Cross-server messaging connected game servers | <code>CsmGameServersConnectedCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                   |                                                                                                                                                                                                                                                 |
| Cross-server messaging message size           | <code>CsmMessageSizeBytes</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                            |                                                                                                                                                                                                                                                 |
| Cross-server messaging published messages     | <code>CsmPublishedMessagesCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                      |                                                                                                                                                                                                                                                 |
| Cross-server messaging received messages      | <code>CsmReceivedMessagesCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                       |                                                                                                                                                                                                                                                 |
| List request quota consumption                | <code>DataStoreConsumedListRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                  | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul>                                                                                                                                                      |
| Read request quota consumption                | <code>DataStoreConsumedReadRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                  | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul>                                                                                                                                                      |
| Remove request quota consumption              | <code>DataStoreConsumedRemoveRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul>                                                                                                                                                      |
| Write request quota consumption               | <code>DataStoreConsumedWriteRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                 | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul>                                                                                                                                                      |
| Request count by API and status               | <code>DataStoreRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                              | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreStatus</code></li><li><code>DataStoreTypeV2</code></li></ul>                                                                                                                     |
| HTTP service request count                    | <code>HttpServiceRequestsCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                       | <ul><li><code>HttpServiceDomains</code> (filter only)</li><li><code>HttpServiceMethod</code></li><li><code>HttpServiceStatus</code></li><li><code>Place</code> (filter only)</li></ul>                                                          |
| HTTP service response time                    | <code>HttpServiceResponseTimeAvg</code>
<code>HttpServiceResponseTimeP10</code>
<code>HttpServiceResponseTimeP50</code>
<code>HttpServiceResponseTimeP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                 | <ul><li><code>HttpServiceDomains</code> (filter only)</li><li><code>HttpServiceMethod</code></li><li><code>Place</code> (filter only)</li></ul>                                                                                                 |
| Memory Store request count by API and status  | <code>MemoryStoreRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                            | <ul><li><code>MemoryStoreOperation</code></li><li><code>MemoryStoreStatus</code></li></ul>                                                                                                                                                      |
| Unexpected out of memory exits                | <code>OomUnexpectedExits</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                             | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Peak concurrent players                       | <code>PeakConcurrentPlayers</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                                                                                          | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |
| Server CPU time                               | <code>CpuTimeAvg</code>
<code>CpuTimeP10</code>
<code>CpuTimeP50</code>
<code>CpuTimeP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                                                 | <ul><li><code>CpuTimeCategory</code></li><li><code>CpuTimeSubCategory</code></li><li><code>Place</code> (filter only)</li></ul>                                                                                                                 |
| Server frame rate                             | <code>ServerFrameRateAvg</code>
<code>ServerFrameRateP10</code>
<code>ServerFrameRateP50</code>
<code>ServerFrameRateP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                                                 | <ul><li><code>Place</code> (filter only)</li></ul>                                                                                                                                                                                              |
| Server memory usage by age                    | <code>MemoryUsageAvg</code>
<code>MemoryUsageP10</code>
<code>MemoryUsageP50</code>
<code>MemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay, None
**Data retention:** 28 days                                                           | <ul><li><code>MemoryUsageCategory</code></li><li><code>MemoryUsageSubCategory</code></li><li><code>Place</code> (filter only)</li></ul>                                                                                                         |
| Server memory usage                           | <code>MemoryUsageAvg</code>
<code>MemoryUsageP10</code>
<code>MemoryUsageP50</code>
<code>MemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay, None
**Data retention:** 28 days                                                           | <ul><li><code>MemoryUsageCategory</code></li><li><code>MemoryUsageSubCategory</code></li><li><code>Place</code> (filter only)</li></ul>                                                                                                         |
| Session time                                  | <code>SessionDurationSecondsAvg</code>
<code>SessionDurationSecondsP10</code>
<code>SessionDurationSecondsP50</code>
<code>SessionDurationSecondsP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days                     | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code> (filter only)</li><li><code>Platform</code></li></ul>                                                                                          |

Related: [Subject index](../../../../Indexes/cloud.md) · [Reference home](../../../../INDEX.md)
