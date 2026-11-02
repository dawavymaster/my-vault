---
title: Manual translations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/localization/manual-translations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/manual-translations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Manual translations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/manual-translations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

When localizing your content, you might need to manually modify your localization table to improve translation quality, add context for when a translation should be used, or even remove unused translation entries.

Whether you have translation entries automatically captured or manually added, all the translation entries are saved to the [cloud localization table](#cloud-localization-table). To modify the localization table, you can perform the following actions:

- [Add source content](add-source-content.md) to the table, either manually or automatically.
- [Remove content](remove-content.md) from the table, such as usernames or other strings that shouldn't be translated.
- [Add translations](add-translations.md) to entries in the table for any supported languages set in your game.

Before making any changes to your table, it's important to understand each field in the [cloud localization table](#cloud-localization-table) to prevent issues or conflicts.



Users with Automatic Translations enabled in their Roblox account settings will still see all manually added translations in your game. See [User-facing setting](index.md#user-facing-setting) for more information.



## Cloud localization table

The localization table is the reference for all translations within your game. It's important to understand each field of the localization table to effectively add or modify entries.

When populated, the table contains all user-facing content within your game that requires translation along with any available translations for specific languages. You can [add source content](add-source-content.md) and [add translations](add-translations.md) to the Cloud Localization Table or [download and upload a `.csv` version of your table](add-translations.md#with-file-upload). Only users who have edit permission for a game can access a game's localization table.

The localization table has the following columns:

<table>
<thead>
  <tr>
    <th>Column</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Source</td>
    <td>A required field containing the in-game source text strings gathered by automatic text capture or manual entry. This is the source text that you intend to translate to other languages. Source text is required before you can add a translation and multiple entries can share the same Source, as long as they have unique **Context** fields. 
 
If you are translating dynamic content, such as partial strings, the Source field must follow one of the supported parameter formats described in [Translate dynamic content](translate-dynamic-content.md). </td>
  </tr>
  <tr>
    <td>Context</td>
    <td>
    An optional field containing a reference to the in-game object containing the source text. You can use the Context field to specify which translation Roblox displays on an object. See <a href="../../production/localization/localize-with-scripting.md#use-context-overrides">Using Context Overrides</a> for more details. 
 
 The Automatic Text Capture system does not auto-fill the Context field and instead populates the **Location** field with similar information.
    </td>
  </tr>
  <tr>
    <td>Example</td>
    <td>An optional field containing any additional information about an entry you may want to include as notes for translators. You can use this field to show manual translators where and when your game uses a specific translation.</td>
  </tr>
  <tr>
    <td>Key</td>
    <td>
    An optional field for implementing [key-based lookup](../../reference/engine/classes/Translator.md) when using localization APIs. You can leave this field empty if you are not using <a href="./localize-with-scripting.md">localization APIs</a> for specific tasks, such as localizing images and sounds.
    </td>
  </tr>
  <tr>
    <td>Location</td>
    <td>
    A field that is auto-filled by the [Automatic Text Capture](#automatic-text-capture) system. It contains a reference to the in-game object containing the source text which can help you or a translator identify where the string is being encountered in your game. This field is either blank or populated by the Automatic Text Capture System. To manually add your own object reference, use the **Context** field.
    </td>
  </tr>
</tbody>
</table>



Some fields in the localization table must be unique to avoid unexpected behavior. Keep in mind the following:

- For all entries, the **Source** field must not be empty.
- No two entries can share the same **Source and Context** values.
- No two entries can share the same **Key**.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
