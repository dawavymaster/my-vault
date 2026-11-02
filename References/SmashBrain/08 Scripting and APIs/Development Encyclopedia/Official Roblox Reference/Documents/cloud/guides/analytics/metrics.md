---
title: Supported metrics and dimensions — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/guides/analytics/metrics.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/analytics/metrics.md
license: CC-BY-4.0 prose; MIT code samples
---

# Supported metrics and dimensions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/analytics/metrics.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Analytics Query API supports numerous metrics and dimensions. Refer to the following tables for the comprehensive list. All values are case-sensitive.

## Supported metrics

### Retention

See [Retention](../../../production/analytics/retention.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Day 1 retention | <code>ForwardD1Retention</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Day 7 retention | <code>ForwardD7Retention</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Day 30 retention | <code>ForwardD30Retention</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Daily cohort retention | <code>DailyCohortRetention</code>

**Granularities:** None, OneDay
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>CohortDay</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Weekly cohort retention | <code>WeeklyCohortRetention</code>

**Granularities:** None, OneWeek
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>CohortWeek</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Stickiness (DAU/MAU) | <code>DauMauStickiness</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |

### Engagement

See [Engagement](../../../production/analytics/engagement.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Average playtime | <code>AveragePlayTimeMinutesPerDAU</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Average session time | <code>AverageSessionLengthMinutes</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Daily active users | <code>DailyActiveUsers</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Monthly active users | <code>MonthlyActiveUsers</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Playtime | <code>TotalPlayTimeHours</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| New user first session retention | <code>TotalSessionsEndedInBucket</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>SessionTimeBucket</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Sessions | <code>Visits</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |

### Monetization

See [Monetization](../../../production/analytics/monetization.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Average revenue per paying user (ARPPU) | <code>AverageRevenuePerPayingUser</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Average revenue per DAU (ARPDAU) | <code>AverageRevenuePerUser</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Revenue | <code>DailyRevenue</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>BalanceType</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>RevenueSource</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Robux Spent (Realtime) | <code>ItemMonetizationRevenue</code>

**Granularities:** OneHour, OneDay, None
**Data retention:** 1468 days | <ul><li><code>CollectibleItemTargetType</code></li><li><code>CollectibleItemTargetTypeId</code></li><li><code>CollectibleItemType</code></li><li><code>ProductKey</code></li><li><code>ProductType</code></li><li><code>SalesLocation</code></li></ul> |
| Paying users | <code>PayingUsers</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Payer conversion rate | <code>PayingUsersCVR</code>

**Granularities:** OneDay, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>Locale</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserO18Eligibility</code></li><li><code>UserSegmentationAccountAge</code></li><li><code>UserSegmentationActivationStatus</code></li><li><code>UserSegmentationEngagementLevel</code></li><li><code>UserSegmentationPayerStatus</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |

### Acquisition

See [Acquisition](../../../production/analytics/acquisition.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Users detail page CTR | <code>ClickCVR</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Play rate per unique user | <code>EndToEndCVR</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Users impression CTR | <code>ImpressionCVR</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Qualified play through rate per user | <code>QualifiedEndToEndCVR</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Unique users with qualified plays | <code>QualifiedUniqueUsersWithPlaySessions</code>

**Granularities:** OneDay, None, OneWeek
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>FunnelSource</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Users with detail page visits | <code>UniqueUsersWithClicks</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Unique users with impressions | <code>UniqueUsersWithImpressions</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |
| Unique users with plays | <code>UniqueUsersWithPlaySessions</code>

**Granularities:** OneDay, None, OneWeek
**Data retention:** 1468 days | <ul><li><code>AcquisitionSource</code></li><li><code>AgeGroupV2</code></li><li><code>FunnelSource</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li><li><code>UserSegmentationPlatformActivationStatus</code></li><li><code>UserSegmentationPlatformSpenderStatus</code></li></ul> |

### Home recommendation signals

See [Discovery](../../../discovery.md#understand-your-metrics-in-creator-analytics).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Play through rate | <code>RFYPlayThroughRate</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| First play bounce rate (0-60s) | <code>RFYDuration0To60</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| First play bounce rate (61-180s) | <code>RFYDuration61To180</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Play days per user (days 2-7) | <code>RFYD2To7PlayDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Play days per user (days 8-28) | <code>RFYD8To28PlayDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Playtime per user (day 1) | <code>RFYD1Playtime</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Playtime per user (days 2-7) | <code>RFYD2To7Playtime</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Playtime per user (days 8-28) | <code>RFYD8To28Playtime</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Intentional co-play days per user (day 1) | <code>RFYD1CoplayDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Intentional co-play days per user (days 2-7) | <code>RFYD2To7CoplayDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Intentional co-play days per user (days 8-28) | <code>RFYD8To28CoplayDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Qualified play sessions per user (day 1) | <code>RFYD1QualifiedPlaySessions</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Qualified play sessions per user (days 2-7) | <code>RFYD2To7QualifiedPlaySessions</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Qualified play sessions per user (days 8-28) | <code>RFYD8To28QualifiedPlaySessions</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Spend days per user (day 1) | <code>RFYD1SpendDay</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Spend days per user (days 2-7) | <code>RFYD2To7SpendDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Spend days per user (days 8-28) | <code>RFYD8To28SpendDays</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Robux spent per user (day 1) | <code>RFYD1RobuxSpend</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Robux spent per user (days 2-7) | <code>RFYD2To7RobuxSpend</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |
| Robux spent per user (days 8-28) | <code>RFYD8To28RobuxSpend</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroupV2</code></li><li><code>Gender</code></li></ul> |

### Performance & Stability

See [Performance](../../../production/analytics/performance.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Client CPU time | <code>ClientCpuTimeAvg</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>ClientCpuTimeCategory</code></li><li><code>ClientCpuTimeSubCategory</code></li><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client crash count | <code>ClientCrashCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client crash rate | <code>ClientCrashRate15m</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client frame rate | <code>ClientFpsAvg</code>
<code>ClientFpsP10</code>
<code>ClientFpsP50</code>
<code>ClientFpsP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client memory usage | <code>ClientMemoryUsageAvg</code>
<code>ClientMemoryUsageP10</code>
<code>ClientMemoryUsageP50</code>
<code>ClientMemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client memory usage percentage | <code>ClientMemoryUsagePercentageAvg</code>
<code>ClientMemoryUsagePercentageP10</code>
<code>ClientMemoryUsagePercentageP50</code>
<code>ClientMemoryUsagePercentageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| CPU core utilization | <code>CpuCoreUtilization</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>Place</code></li></ul> |
| Unexpected out of memory exits | <code>OomUnexpectedExits</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Peak concurrent players | <code>PeakConcurrentPlayers</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |
| Client API calls in first 60s after join | <code>RotraceTotalCalls</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 365 days | <ul><li><code>SimplifiedUrl</code></li></ul> |
| Server CPU time | <code>CpuTimeAvg</code>
<code>CpuTimeP10</code>
<code>CpuTimeP50</code>
<code>CpuTimeP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>CpuTimeCategory</code></li><li><code>CpuTimeSubCategory</code></li><li><code>Place</code></li></ul> |
| Server crashes | <code>ServerCrashCount</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>CrashType</code></li><li><code>Place</code></li></ul> |
| Server frame rate | <code>ServerFrameRateAvg</code>
<code>ServerFrameRateP10</code>
<code>ServerFrameRateP50</code>
<code>ServerFrameRateP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>Place</code></li></ul> |
| Server memory usage by age | <code>MemoryUsageAvg</code>
<code>MemoryUsageP10</code>
<code>MemoryUsageP50</code>
<code>MemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay, None
**Data retention:** 28 days | <ul><li><code>MemoryUsageCategory</code></li><li><code>MemoryUsageSubCategory</code></li><li><code>Place</code></li><li><code>ServerAgeBucket</code></li></ul> |
| Server memory usage | <code>MemoryUsageAvg</code>
<code>MemoryUsageP10</code>
<code>MemoryUsageP50</code>
<code>MemoryUsageP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay, None
**Data retention:** 28 days | <ul><li><code>MemoryUsageCategory</code></li><li><code>MemoryUsageSubCategory</code></li><li><code>Place</code></li><li><code>ServerAgeBucket</code></li></ul> |
| Session time | <code>SessionDurationSecondsAvg</code>
<code>SessionDurationSecondsP10</code>
<code>SessionDurationSecondsP50</code>
<code>SessionDurationSecondsP90</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryGroup</code></li><li><code>OperatingSystem</code></li><li><code>Place</code></li><li><code>PlaceVersion</code></li><li><code>Platform</code></li></ul> |

### Economy

See [Economy](../../../production/analytics/economy-events.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Average wallet balance | <code>EconomyAverageWalletBalance</code>

**Granularities:** OneDay, OneHour, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CurrencyType</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Transaction amount | <code>EconomyTransactionAmount</code>

**Granularities:** OneDay, OneHour, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CurrencyType</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FlowType</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>ItemSku</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li><li><code>TransactionType</code></li></ul> |
| Transactions | <code>EconomyTransactionCount</code>

**Granularities:** OneDay, OneHour, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CurrencyType</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FlowType</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>ItemSku</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li><li><code>TransactionType</code></li></ul> |

### Funnels

See [Funnels](../../../production/analytics/funnel-events.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Cohort completion rate | <code>FunnelCohortCompletionRate</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Session cohort completion rate | <code>FunnelCohortSessionCompletionRate</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Churn | <code>FunnelStepChurnRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Step completion | <code>FunnelStepCompletionRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Total conversion | <code>FunnelStepOverallCompletionRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Total Sessions | <code>FunnelStepTotalCount</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Churn | <code>FunnelUserChurnRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Total conversion | <code>FunnelUserOverallCompletionRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Step completion | <code>FunnelUserStepCompletionRate</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |
| Total users | <code>FunnelUserTotalCount</code>

**Granularities:** None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>FunnelName</code></li><li><code>FunnelStep</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |

### Custom Events

See [Custom Events](../../../production/analytics/custom-events.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Custom events | <code>CustomEventAvgPerUserValue</code>
<code>CustomEventAvgValue</code>
<code>CustomEventCount</code>
<code>CustomEventCountUser</code>
<code>CustomEventMaxValue</code>
<code>CustomEventMinValue</code>
<code>CustomEventSumValue</code>

**Granularities:** OneDay, OneHour, OneWeek, OneMonth, None
**Data retention:** 1468 days | <ul><li><code>AgeGroup</code></li><li><code>CustomEventName</code></li><li><code>CustomField1</code></li><li><code>CustomField2</code></li><li><code>CustomField3</code></li><li><code>Gender</code></li><li><code>IsNewUser</code></li><li><code>OperatingSystem</code></li><li><code>PayerStatus</code></li><li><code>Platform</code></li></ul> |

### Thumbnails

See [Thumbnails](../../../production/publishing/thumbnails.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Average session length by thumbnail | <code>ThumbnailAverageSessionLengthMinutes</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |
| Impressions by thumbnail | <code>ThumbnailImpressions</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |
| 7D Qualified Play Through Rate by Thumbnail (Cumulative) | <code>ThumbnailL7QualifiedPTR</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |
| Qualified play through rate by thumbnail | <code>ThumbnailQualifiedPTR</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |
| Qualified plays by thumbnail | <code>ThumbnailQualifiedPlays</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |
| Winning segments by thumbnail | <code>ThumbnailWinningSegments</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 30 days | <ul><li><code>ThumbnailAsset</code></li><li><code>ThumbnailList</code></li></ul> |

### Speech-to-Text

See [Speech-to-Text](../../../tutorials/use-case-tutorials/audio/speech-to-text.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Audio transcription API responses by status | <code>SpeechToTextTranscriptionStatuses</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>SpeechToTextTranscriptionStatus</code></li></ul> |
| Audio transcription API usage | <code>SpeechToTextTranscriptionUsage</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>SpeechToTextTranscriptionStatus</code></li></ul> |

### Text-to-Speech

See [Text-to-Speech](../../../tutorials/use-case-tutorials/audio/add-text-to-speech.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Audio generation API asset generation successes | <code>TextToSpeechAssetSuccesses</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | |
| Audio generation API responses by status | <code>TextToSpeechRawAudioErrors</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>TextToSpeechRawAudioStatus</code></li></ul> |
| Audio generation API usage | <code>TextToSpeechRawAudioSuccesses</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>TextToSpeechRawAudioStatus</code></li></ul> |

### Matchmaking

See [Matchmaking](../../../matchmaking/analytics.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Categorical custom signal similarity ratio | <code>MatchmakingCategoricalCustomSignalsSimilarityRatioAvg</code>
<code>MatchmakingCategoricalCustomSignalsSimilarityRatioP10</code>
<code>MatchmakingCategoricalCustomSignalsSimilarityRatioP50</code>
<code>MatchmakingCategoricalCustomSignalsSimilarityRatioP90</code>

**Granularities:** OneHour, OneDay, None
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Locale</code></li><li><code>MatchmakingCategoricalCustomSignal</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Numerical custom signal difference | <code>MatchmakingNumericCustomSignalsDifferenceAvg</code>
<code>MatchmakingNumericCustomSignalsDifferenceP10</code>
<code>MatchmakingNumericCustomSignalsDifferenceP50</code>
<code>MatchmakingNumericCustomSignalsDifferenceP90</code>

**Granularities:** OneHour, OneDay, None
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Locale</code></li><li><code>MatchmakingNumericCustomSignal</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Age difference | <code>MatchmakingSignalsAgeDifferenceAvg</code>
<code>MatchmakingSignalsAgeDifferenceP10</code>
<code>MatchmakingSignalsAgeDifferenceP50</code>
<code>MatchmakingSignalsAgeDifferenceP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Common text chat ratio | <code>MatchmakingSignalsCommonChatGroupRatioAvg</code>
<code>MatchmakingSignalsCommonChatGroupRatioP10</code>
<code>MatchmakingSignalsCommonChatGroupRatioP50</code>
<code>MatchmakingSignalsCommonChatGroupRatioP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Common device ratio | <code>MatchmakingSignalsCommonDeviceTypeRatioAvg</code>
<code>MatchmakingSignalsCommonDeviceTypeRatioP10</code>
<code>MatchmakingSignalsCommonDeviceTypeRatioP50</code>
<code>MatchmakingSignalsCommonDeviceTypeRatioP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Common language ratio | <code>MatchmakingSignalsCommonLanguageRatioAvg</code>
<code>MatchmakingSignalsCommonLanguageRatioP10</code>
<code>MatchmakingSignalsCommonLanguageRatioP50</code>
<code>MatchmakingSignalsCommonLanguageRatioP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Estimated ping | <code>MatchmakingSignalsEstimatePingAvg</code>
<code>MatchmakingSignalsEstimatePingP10</code>
<code>MatchmakingSignalsEstimatePingP50</code>
<code>MatchmakingSignalsEstimatePingP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Occupancy ratio | <code>MatchmakingSignalsOccupancyRatioAvg</code>
<code>MatchmakingSignalsOccupancyRatioP10</code>
<code>MatchmakingSignalsOccupancyRatioP50</code>
<code>MatchmakingSignalsOccupancyRatioP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Play history difference | <code>MatchmakingSignalsPlayHistoryDifferenceAvg</code>
<code>MatchmakingSignalsPlayHistoryDifferenceP10</code>
<code>MatchmakingSignalsPlayHistoryDifferenceP50</code>
<code>MatchmakingSignalsPlayHistoryDifferenceP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Average friends match ratio | <code>MatchmakingSignalsPreferredPlayerMatchRatioAvg</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |
| Voice chat ratio | <code>MatchmakingSignalsVoiceChatRatioAvg</code>
<code>MatchmakingSignalsVoiceChatRatioP10</code>
<code>MatchmakingSignalsVoiceChatRatioP50</code>
<code>MatchmakingSignalsVoiceChatRatioP90</code>

**Granularities:** OneHour, OneDay
**Data retention:** 90 days | <ul><li><code>AgeGroup</code></li><li><code>Country</code></li><li><code>Locale</code></li><li><code>Place</code></li><li><code>Platform</code></li></ul> |

### Data Store

See [Data Store](../../../cloud-services/data-stores/observability.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| List request quota consumption | <code>DataStoreConsumedListRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Read request quota consumption | <code>DataStoreConsumedReadRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Remove request quota consumption | <code>DataStoreConsumedRemoveRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Write request quota consumption | <code>DataStoreConsumedWriteRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreRequestSource</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| List quota usage | <code>DataStoreListRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreTypeV2</code></li></ul> |
| List quota usage | <code>DataStoreListRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Read quota usage | <code>DataStoreReadRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreTypeV2</code></li></ul> |
| Read quota usage | <code>DataStoreReadRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Remove quota usage | <code>DataStoreRemoveRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreTypeV2</code></li></ul> |
| Remove quota usage | <code>DataStoreRemoveRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Request count by API and status | <code>DataStoreRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreStatus</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Request count by API | <code>DataStoreRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Request count by status | <code>DataStoreRequestsByStatus</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreStatus</code></li><li><code>DataStoreTypeV2</code></li></ul> |
| Storage usage | <code>DataStoreStorageUsageBytes</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | |
| Write quota usage | <code>DataStoreWriteRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreTypeV2</code></li></ul> |
| Write quota usage | <code>DataStoreWriteRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>DataStoreOperation</code></li><li><code>DataStoreTypeV2</code></li></ul> |

### Memory Stores

See [Memory Stores](../../../cloud-services/memory-stores/observability.md).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Memory usage | <code>MemoryStoreMemoryUsageBytes</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | |
| API request units | <code>MemoryStoreRequestUnitsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryStoreOperation</code></li></ul> |
| Request count by API and status | <code>MemoryStoreRequests</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryStoreOperation</code></li><li><code>MemoryStoreStatus</code></li></ul> |
| Request count by API | <code>MemoryStoreRequestsByEndpoint</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryStoreOperation</code></li></ul> |
| Request count by status | <code>MemoryStoreRequestsByStatus</code>

**Granularities:** OneMinute, HalfHour, OneHour, OneDay
**Data retention:** 28 days | <ul><li><code>MemoryStoreStatus</code></li></ul> |

### Safety

See [Safety](../../../safety.md#understand-your-safety-analytics).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Total abuse reports | <code>TotalAbuseReports</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AbuseCategory</code></li><li><code>AbuseChannel</code></li></ul> |
| Abuse report submitters per 1000 playtime hours | <code>UniqueAbuseReportSubmittersPer1000PlaytimeHours</code>

**Granularities:** OneDay
**Data retention:** 1468 days | <ul><li><code>AbuseCategory</code></li><li><code>AbuseChannel</code></li></ul> |

### Advertising

See [Rewarded Video Ads](../../../production/promotion/rewarded-video-ads.md#analytics).

| Name | Metric | Supported dimensions |
| --- | --- | --- |
| Impressions | <code>AdsPublisherReportingTotalImpressions</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li></ul> |
| Total revenue | <code>AdsPublisherReportingTotalRevenueRobux</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>Platform</code></li></ul> |
| Rewarded video daily unique viewers | <code>AdsPublisherReportingVideo2DDailyUniqueViewer</code>

**Granularities:** OneDay, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>PlacementType</code></li><li><code>Platform</code></li></ul> |
| Rewarded video earnings per mille (EPM) | <code>AdsPublisherReportingVideo2DEpmNoUnvalidatedPc</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdRewardId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>PlacementType</code></li><li><code>Platform</code></li></ul> |
| Rewarded video impressions | <code>AdsPublisherReportingVideo2DImpressions</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdRewardId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>PlacementType</code></li><li><code>Platform</code></li></ul> |
| Rewarded video earnings | <code>AdsPublisherReportingVideo2DRevenueRobux</code>

**Granularities:** OneDay, OneHour, None
**Data retention:** 1468 days | <ul><li><code>AdFormat</code></li><li><code>AdInstanceName</code></li><li><code>AdPlacementId</code></li><li><code>AdRewardId</code></li><li><code>AdsPublisherReportingDataVersion</code></li><li><code>Country</code></li><li><code>Gender</code></li><li><code>OperatingSystem</code></li><li><code>PlacementType</code></li><li><code>Platform</code></li></ul> |

Related: [Subject index](../../../../Indexes/cloud.md) · [Reference home](../../../../INDEX.md)
