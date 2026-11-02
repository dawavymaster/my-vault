---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/experience-notifications/analytics-notification-summary.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/experience-notifications/analytics-notification-summary.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/experience-notifications/analytics-notification-summary.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The summary section serves as a snapshot of the aggregate performance of your notifications. A minimum of 100 aggregate impressions is required to display the performance statistics.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/open-cloud/experience-notifications/Analytics-Summary.png)

<table>
<thead>
  <tr>
    <th>Statistic</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**Opted-in Users**</td>
    <td>The total number of users that have turned on notifications for your game. Please note that this does include users under the age of 13 who are only able to receive notification of [experience updates](../../production/promotion/experience-events.md#announce-experience-updates), not personalized [experience notifications](../../production/promotion/experience-notifications.md).</td>
  </tr>
  <tr>
    <td>**Impressions**</td>
    <td>The total number of user impressions all of your notifications have received in aggregate.</td>
  </tr>
  <tr>
    <td>**Clicks**</td>
    <td>The total number of clicks all of your notifications have received in aggregate.</td>
  </tr>
  <tr>
    <td>**CTR**</td>
    <td>The rate at which users are clicking on your notifications, calculated as the ratio of clicks to impressions.</td>
  </tr>
	<tr>
    <td>**Turn Off**</td>
    <td>The rate at which users are turning off notifications for your game directly from your notifications, calculated as the ratio of turn off actions to impressions.</td>
  </tr>
	<tr>
    <td>**Dismiss**</td>
    <td>The rate at which users are dismissing your notifications, calculated as the ratio of dismiss actions to impressions.</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
