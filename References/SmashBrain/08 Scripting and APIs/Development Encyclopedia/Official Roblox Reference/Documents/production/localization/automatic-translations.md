---
title: Automatic translation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/localization/automatic-translations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/automatic-translations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Automatic translation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/localization/automatic-translations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Automatic translation** is a tool that automatically collects and translates strings in your game. This tool is available on any game and allows you to immediately begin displaying translated strings in your game and broadening your potential audience.

## How automatic translation works

Automatic translation works by first [collecting strings](#enable-automatic-text-capture) encountered within the game, either through testing or playing. Once these strings are captured, Roblox automatically translates the strings on your game's localization table.

After collecting these strings, you can [enable translations](#enable-translations) for your game to automatically display the captured strings for users who have their default language settings set to the translated language.

Automatic translation only provides automated translations for blank entries on the localization table and doesn't override any existing translations, including any [manual translations](manual-translations.md) made by a developer or translator. For example, if you manually clear a translation for an entry, the tool assumes that you don't want to translate that entry.

## Enable automatic text capture

Automatic Text Capture (ATC) captures text strings from UI elements in your game and adds them to your translation table. When enabled, the ATC tool adds text from UI elements encountered by users within your game or during Studio testing.

ATC evaluates over time which strings should be added to your translation table, so it may take up to a few days for new strings to appear in Translator Portal after users encounter them. If you require strings to be captured immediately, you can use the [Studio text capture process](#text-capture-in-studio).

ATC only captures text objects that have [AutoLocalize](../../reference/engine/classes/GuiBase2d.md) enabled. If you do not want ATC to collect a certain text string, such as a name or unique text entry, disable this property. Note that for [TextBox](../../reference/engine/classes/TextBox.md) objects, only [PlaceholderText](../../reference/engine/classes/TextBox.md) is captured; the assumption is that strings in [Text](../../reference/engine/classes/TextBox.md) were provided by the player.

To enable Automatic Text Capture:

1. In localization settings, navigate to **Settings**.
2. Enable **Capture text from experience UI while users play**.

   [Upstream media: The Localization Settings section highlighting the toggle for Capture text from Experience UI while users play.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Portal-Enable-ATC.png)



ATC can not capture some game objects. These objects may require special handling with <a href="./localize-with-scripting.md">localization scripts</a>. The current exemptions are:
<ul>
<li>The default Roblox leaderboards and chat</li>
<li>Items or tools owned by a player</li>
<li>Images with embedded text</li>
<li>Badge names and descriptions pulled from the platform</li>
<li>Pass names and descriptions pulled from the platform</li>
</ul>



### Text capture in Studio

There may be situations in which you need to immediately capture strings to your translation table. In these cases, you can use the text capture tool in Studio to capture strings while playtesting. These strings will be added to the localization table within 1–2 minutes of encountering them.

To enable text capture in Studio:

1. In Studio, open **Localization Tools** from the **Window**&nbsp;⟩ **Localization** menu.
2. Enable **Automatic Text Capture**.

   [Upstream media: The in-Studio localization tool showing ATC toggle enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/ATC-Studio-Enabled.png)

Studio text capture stays on if you start and stop playtesting within the same Studio session, but must be enabled again when you start a new Studio session.

### Automatic cleanup

ATC also checks your game for strings that no longer exist, such as usernames or strings related to a past event. By default, the tool will remove these stale entries when it identifies them. Only auto-scraped strings with automatic translations will be removed; strings that were manually added or that have manual translations will not be impacted.

If you do not want ATC to clean up your localization table, navigate to your localization settings and disable the second ATC toggle:

[Upstream media: The Localization Settings section highlighting the toggle for enabling Roblox to remove stale entries.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Portal-Enable-ATC-Auto.png)

## Enable translations

Once strings are captured to your localization table, follow these steps to enable translated content:

1. In your game's localization page, navigate to **Settings**.
2. Enable **Use Translated Content**.

   [Upstream media: The Localization Settings section highlighting the toggle for enabling Roblox to use translated content in the game.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Portal-Use-Translated-Content.png)

3. Navigate to the **Languages** tab.
4. Enable any supported languages for automatic translations.

   - **Experience Information** refers to the name and description of your game.
   - **Experience Strings & Products** refers to the text that appears within your game.

   [Upstream media: The Localization Languages section highlighting the per-language toggles for automatic translation.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Portal-Automatic-Translation.png)

### Automatic translation quotas

Roblox has initial and monthly quotas for automatic translation. The initial quota determines how many string entries you can translate when you localize your game for the first time. After you use up the initial quota, any subsequent translations come from your monthly quota, which resets every month.

You can track your automatic translation quota usage on your game's localization page:

[Upstream media: The Localization Languages section depicting the Automatic Translation Quotas at the top of the page, including the date of the monthly quota renewal.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Automatic-Translation-Quotas.png)

Quotas are calculated on a **per-character** and **per-language basis**. For example, automatically translating the source string "hello" into 10 different languages will count as 5×10 (50) characters towards your quota.

### Automatic translation updates

As the automatic translation tool improves, more accurate translations may become available for existing strings. When these updates become available, Roblox refreshes any automatic translations. Automatic translation updates will appear in your translation history.

[Upstream media: A translation history log displays at the bottom of each translation entry.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Update-Log.png)

If you have a specific translation that you want to remain unchanged, you can lock the entry to ensure it will not be impacted by any updates.

[Upstream media: A ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/localization/Lock-Translations.png)



By locking an entry, you are approving the translation and turning it into a manual entry. This means it will not be impacted by any automatic translation updates, including safety-related updates. If, in the future, it is discovered that the translation violates policy, your game will still be subject to moderation.



By default, manually added strings and strings with manual translations are locked. If you unlock an entry, it will be impacted by both automatic translation updates and ATC if it is enabled. If you want to generate a new automatic translation for a previously changed or cleared translation, unlock the entry.

## Supported languages

Roblox supports automatic translation between the languages listed below. Currently, Roblox Translate will always assume that source strings are in the game's [source language](index.md#setting-source-language).

<table>
<thead>
  <tr>
    <th>Currently supported languages for automatic translation</th>
  </tr>
</thead>
<tbody>
    <tr>
    <td>Arabic</td>
  </tr>
  <tr>
    <td>Chinese (Simplified)</td>
  </tr>
  <tr>
    <td>Chinese (Traditional)</td>
  </tr>
   <tr>
    <td>English</td>
  </tr>
  <tr>
    <td>French</td>
  </tr>
  <tr>
    <td>German</td>
  </tr>
  <tr>
    <td>Hindi</td>
  </tr>
  <tr>
    <td>Indonesian</td>
  </tr>
  <tr>
    <td>Italian</td>
  </tr>
  <tr>
    <td>Japanese</td>
  </tr>
  <tr>
    <td>Korean</td>
  </tr>
  <tr>
    <td>Polish</td>
  </tr>
  <tr>
    <td>Portuguese</td>
  </tr>
  <tr>
    <td>Russian</td>
  </tr>
  <tr>
    <td>Spanish</td>
  </tr>
  <tr>
    <td>Thai</td>
  </tr>
  <tr>
    <td>Turkish</td>
  </tr>
  <tr>
    <td>Vietnamese</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
