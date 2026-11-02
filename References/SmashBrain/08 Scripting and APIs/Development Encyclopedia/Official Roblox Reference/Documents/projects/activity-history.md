---
title: Activity History — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/activity-history.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/activity-history.md
license: CC-BY-4.0 prose; MIT code samples
---

# Activity History

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/activity-history.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Activity History** is a shared log of key changes within a game. Each entry tells you what changed, who changed it, and when they made the change.

1. From Studio's **Window** menu, open **Activity History**. Events are displayed in chronological order, with the most recent appearing first.

   [Upstream media: A view of the Activity History window showing various changes and updates.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Activity-History.png)

1. If you have a large number of events, you can filter them by type or collaborator.
1. If you want to manage the configuration or get more details on a change, use the **&ctdot;** menu next to each event to get a link to the setting in either Studio or the Creator Hub.

## Event reference

Most events are visible in both Studio and the game's **Activity History** page on the [Creator Dashboard](https://create.roblox.com/dashboard/creations), although some are only visible in one location or the other.

### Place configuration

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
Place published | &check; | &check;
Place name changed | &check; | &check;
Place description changed | &check; | &check;
Place added to game | | &check;
Place removed from game | | &check;
**Allow place to be copied as a template using Create Place API** changed | &check; | &check;
**Allow place to be updated using Save Place API** changed | &check; | &check;

### Place edits

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
Script draft committed | &check; | &nbsp;

### Game configuration

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
Audience access changed | &check; | &check;
Game name changed | &check; | &check;
Game description changed | &check; | &check;
Game archived | &check; | &check;
Age recommendation questionnaire updated | &check; | &check;
**Shut down all servers** used | &check; | &check;
Playable devices changed | &check; | &check;
**Enable Studio Access to API Services** enabled or disabled | &check; | &check;

### Monetization settings

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
**Paid Access** enabled or disabled | &check; | &check;
Paid access price changed | &check; | &check;
**Allow Private Servers** enabled or disabled | &check; | &check;
Private servers price changed | &check; | &check;

### Notifications

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
Notification string created | | &check;
Notification string deleted | | &check;
Notification string updated | | &check;

For more information, see [Experience notifications](../production/promotion/experience-notifications.md).

### Collaboration permissions

Event | Shown in Studio | Shown in Creator Hub
:--- | :---: | :---:
Collaborator added with edit or play permissions | &check; | &check;
Collaborator permissions level changed | &check; | &check;
Collaborator removed | &check; | &check;
Group given play permissions | &check; | &check;
Group with play permissions removed | &check; | &check;
Group role's permissions to this game changed | &check; | &check;

For more information, see [Roles and permissions](groups.md#roles-and-permissions).

Related: [Subject index](../../Indexes/projects.md) · [Reference home](../../INDEX.md)
