---
title: Deep links — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/promotion/deeplinks.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/deeplinks.md
license: CC-BY-4.0 prose; MIT code samples
---

# Deep links

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/deeplinks.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Deep links let you send users to a specific place in a game, which can
make the process of joining more seamless, help users find their friends, and provide traffic attribution. The optional launch data in these links lets you customize the user experience when someone joins.



This process is deprecated. To create public deep links, use [share links](share-links.md).



## Construct a deep link

A deep link URL consists of a URL format along with parameters that you specify.
The following sections describe how to construct each format.

### URL parameters

Deep links support the following URL parameters. All are optional unless otherwise noted.

Parameter | Description
:--- | :---
`placeId` | The place ID to join. Required unless `userId` is specified.
`userId` | The user ID to join. Results in a "Followed user has left the game" error if the user left the game or is offline.
`accessCode` | The private server access code.
`linkCode` | The private server link code.
`gameInstanceId` | The unique identifier of the game instance to join, also called the [DataModel.JobId](../../reference/engine/classes/DataModel.md).
`launchData` | Additional information that you want to include within the deep link, such as promotional codes or coordinates. Process using the [Player:GetJoinData()](../../reference/engine/classes/Player.md) method. See [Include launch data](invite-prompts.md#include-launch-data).

### Requirements and guidelines

- You must URL encode special characters, such as spaces. These characters are
  automatically decoded when the user joins your game.
- The decoded launch data can't exceed 200 bytes.
- You can store more complex data as a JSON string and decode it with
  [HttpService:JSONDecode()](../../reference/engine/classes/HttpService.md) on the server.
- Don't send confidential information in the `launchData` parameter; it's fully
  visible in the URL. Further, users can modify the URL, so the data might not
  be authentic.

### Web list to app

This format sends users to the Roblox game page on the web and then
launches the Roblox app. The provided example provides a place ID and a URL
encoded launch data string.

<table>
  <tr>
    <th scope="row">**Format**</th>
    <td>`https://www.roblox.com/games/start?placeId=<id>&launchData=<string>`</td>
  </tr>
  <tr>
    <th scope="row">**Example**</th>
    <td><a href="https://www.roblox.com/games/start?placeId=6900305353&launchData=%7B%22roomId%22%3A%202%7D">Example Link</a></td>
  </tr>
</table>

### Direct to app

This format sends users directly to the Roblox app. The provided example
provides a place ID and a URL encoded launch data string.

<table>
  <tr>
    <th scope="row">**Format**</th>
    <td>`roblox://placeId=<id>&launchData=<string>`</td>
  </tr>
  <tr>
    <th scope="row">**Example**</th>
    <td><a href="roblox://placeId=6900305353&launchData=%7B%22roomId%22%3A%202%7D">Example Link</a></td>
  </tr>
</table>

### Deferred

For users who don't have Roblox installed on their mobile devices, use the
AppsFlyer version of a deep link to let users download the Roblox app and then
follow the deep link. To construct this type of deep link, specify the
`https://ro.blox.com/Ebh5?` prefix. Provide the "direct to app" deep link with
the `af_dp` parameter and the "web listing to app" deep link with the
`af_web_dp` parameter, which are described in the previous sections.

<table>
  <tr>
    <th scope="row">**Format**</th>
    <td>`ro.blox.com/Ebh5?af_dp=<direct_to_app_link>&af_web_dp=<web_listing_to_app_link>`</td>
  </tr>
  <tr>
    <th scope="row">**Example**</th>
    <td>`ro.blox.com/Ebh5?af_dp=roblox%3A%2F%2FplaceId%3D6900305353%26launchData%3D%257B%2522roomId%2522%253A%25202%257D&af_web_dp=https%3A%2F%2Fwww.roblox.com%2Fgames%2Fstart%3FplaceId%3D6900305353%26launchData%3D%257B%2522roomId%2522%253A%25202%257D`</td>
  </tr>
</table>

## Process a deep link

In your game, obtain the launch data with the [Player:GetJoinData()](../../reference/engine/classes/Player.md)
method, which returns a [dictionary](../../luau/tables.md). In that dictionary,
the `LaunchData` key contains the string that you specified in the `launchData`
parameter of your deep link.

See the [Player:GetJoinData()](../../reference/engine/classes/Player.md) reference documentation for code samples on
how to process launch data.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
