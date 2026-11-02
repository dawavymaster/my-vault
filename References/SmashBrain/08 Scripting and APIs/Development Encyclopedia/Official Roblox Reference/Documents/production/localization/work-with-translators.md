---
title: Work with translators — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/localization/work-with-translators.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/work-with-translators.md
license: CC-BY-4.0 prose; MIT code samples
---

# Work with translators

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/work-with-translators.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

When translating content in your game to a language that you are not familiar with, it's beneficial to work with a native speaker of that language to add or review any translations. Use the following tools to manage translators for your game:

- [Add other Roblox users or groups](#add-translators) to help you translate your game,
- [Access localization reports](#translation-analytics) to track the contributions and translation coverage of your Roblox translators.
- Share the `.csv` file of your localization table with a [Non-Roblox translator](#work-with-non-roblox-translators).



Before working with any translators, make sure you set your <a href="../localization/index.md#set-source-language">source</a> and <a href="../localization/index.md#set-supported-languages">supported languages</a> in the game's localization settings.



## Add translators

You can add Roblox users or groups as translators in your game's [localization page](index.md#localization-settings). Adding Roblox users as translators allows you to leverage all the benefits of Roblox's translation tools such as managing group-level permissions and viewing translation analytics.

Game owners and translators can manage, edit, and review translations and translators. Translators can see your string entries and edit translations for any of your supported languages. Translators can not configure any localization settings, add or delete any localization table entries, or grant translator permissions to any users or groups.

To add a Roblox user or group as a translator:

1. Navigate to your game's **Localization Page**.
2. Navigate to the **Translators** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Translators-Tab.png)

3. Click the **Invite Translators** button.
4. If adding an individual, select either by **Username** or by **User ID** under the options and select the correct user from the dropdown.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Invite-User-As-Translator.png)

5. If adding a group, input the **group ID** and select the right group from the dropdown and the selected roles.
6. Click **Confirm** once you have selected the users or groups you want to add.

## Access the Translator Portal

All translators that you add to your game can access the **Translator Portal**, a translator specific page that provides access to your game's localization table.

In the Translator Portal, translators can edit translations for all supported languages, and see translation history, including the time the translation was added and the translation contributor.

To share a direct link to your game's Translator Portal:

1. Navigate to the **Translators** tab.
2. Copy the link by clicking the **Share Link** button.
3. Send the link to any Roblox user with translator permissions so they can access the Translator Portal directly.

To access a game's Translator Portal from the Creator Dashboard:

1. Navigate to the [Creator Dashboard](https://create.roblox.com).
2. Navigate to the Translator Portal via the left navigation.
3. Select the game you want to translate, or search for it via the search bar.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Translator-Portal.png)

## Translation analytics

As translators add translations, Roblox compiles translation reports every two weeks that give you visibility into what your translation coverage looks like for each supported language and which translators have been contributing.

To download a translation report:

1. In your game's localization page, click **Reports**.
2. Select a date range for the report in the dropdown.
3. Click **Download**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Translation-Reports.png)

## Work with non-Roblox translators

You can work with translators who do not have Roblox accounts by downloading your game's localization table as a `.csv` and having your translators add directly to the spreadsheet file. Once your translators have added their contributions, you can re-upload the `.csv` file through Studio. When adding translations through this workflow, translation analytics does not capture translator contributions and detailed history.

See [Add translations with file upload](manual-translations.md#add-translations-with-file-upload) for more information on downloading your game's localization spreadsheet.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
