> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Localization

How to get a Roblox game translated (mostly automatic), what not to translate, and how to design UI that survives longer text. Checked 2026-10-02.

## Why bother
- Most Roblox players are outside the US: about 29% Asia-Pacific, 28% US/Canada, 23% Europe, 20% rest (2025). Brazil, Indonesia, Philippines, Mexico, India are fast-growing.
- Automatic translation is free (within quota) and takes minutes to turn on. Do it for every game.
- Translated name/description/thumbnails help discovery in those countries (Getting Players, Thumbnails and Icons).

## Languages that matter (rough order for kid simulators)
1. English
2. Portuguese (Brazil)
3. Spanish (Latin America)
4. Indonesian
5. Filipino/Tagalog players mostly read English; check analytics
6. Russian, Turkish, Thai, Vietnamese, German, French, Arabic, Japanese, Korean
Check your own split in Creator Hub analytics (by country/language) before paying for manual work (Analytics Guide). Exact 2026 country rankings: unverified.

## Automatic translation
- Supported (2026): Arabic, Chinese (Simplified), Chinese (Traditional), English, French, German, **Hindi** (new 2026), Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Thai, Turkish, Vietnamese. **Dutch** coming late 2026.
- Turn on: Creator Hub > game > **Localization** > Settings:
  1. "Capture text from experience UI while users play" (**Automatic Text Capture**, ATC).
  2. "Use Translated Content".
  3. Languages tab: enable automatic translation per language.
- ATC collects text from GuiObjects with `AutoLocalize = true` as players see it. New strings appear in the localization table within a few days of being seen live.
- Quota: per character per language ("hello" into 10 languages = 50). Initial + monthly quota; usage shown on the Localization page.
- Manual translations are never overwritten; **lock** a translation to keep it.

## What ATC does NOT capture
- Default leaderboard and chat (chat has its own auto translation).
- Text baked into images (titles in PNGs, button art). Keep words out of images, or make per-language images.
- Badge / pass / product names from the platform (translate those in Creator Hub per item).
- TextBox text (only placeholder).
- Text built at runtime that changes every time ("You got 1,234 Wins!") produces endless unique strings. Use a pattern instead (below).

## Dynamic text: use keys and parameters
```lua
-- Localization table entry (Key: "GotWins", Source: "You got {1} Wins!")
local LocalizationService = game:GetService("LocalizationService")
local player = game.Players.LocalPlayer
local ok, translator = pcall(LocalizationService.GetTranslatorForPlayerAsync, LocalizationService, player)

local function t(key: string, ...: any): string
	if ok then
		local good, text = pcall(translator.FormatByKey, translator, key, { ... })
		if good then return text end
	end
	return key -- fallback; better: keep an English table in code
end

label.Text = t("GotWins", Format.short(wins)) -- number formatted by our formatter
```
- Format numbers yourself first ("1.2M"), then pass as a parameter. Don't let them be translated.
- For player-made text that must be translated live there is an Open Cloud **TranslateText** API (early, rate-limited). Usually skip.

## Keep untranslated
- Player names, pet/fighter proper names if they are brand names (set `AutoLocalize = false` on that label, or lock the entry to the same text).
- Numbers, currency abbreviations (K, M, B, T, Qa...) from our one formatter (`RS.AnimeGame.Format`).
- Codes ("UPDATE3"), the game name (unless you choose a local name), Discord/group names.
- Debug/admin UI.

## LocalizationService basics
- `player.LocaleId` / `LocalizationService.RobloxLocaleId` = the player's language ("pt-br").
- `LocalizationService:GetTranslatorForPlayerAsync(player)` = translator for UI.
- Localization tables can live in the game (`LocalizationTable` instances) or the cloud table (Creator Hub). Cloud table is what ATC fills; prefer it.
- Locale-level support (e.g. pt-br vs pt-pt) was added late 2025 (unverified details).

## Testing languages in Studio
- **Localization tools** (Plugins/Window > Localization): enable text capture during playtest (strings added within 1-2 minutes), and pick a test language to see the game in it.
- Check every menu in German or Portuguese (long words) and Arabic (right-to-left text, but Roblox UI layout stays left-to-right).
- Check in Thai / Japanese / Hindi that the font shows the characters (some custom fonts don't have them; Roblox falls back, may look different).

## Designing UI for longer text
- Translations are often 30-50% longer than English (German, Portuguese, Russian).
- Use `TextScaled` with `UITextSizeConstraint` (MaxTextSize) or fixed size + `TextWrapped`; leave 40% spare width.
- Short labels: icons + numbers beat words for young players anyway.
- No text in images. No text that must fit an exact shape.
- Don't build sentences from pieces ("You have " .. n .. " pets") — word order changes between languages. Use one key with `{1}`.

## Game page and thumbnails
- Creator Hub > Localization > translate **name, description**, and upload per-language **thumbnails and icon**.
- Auto translation can fill name/description; review the top 2-3 languages yourself (or with a translator tool) because the name is the most important text.
- Per-language thumbnails with translated text help CTR in Brazil/LatAm. See Thumbnails and Icons.

## Voice and speech
- Text chat is auto-translated between players already.
- Real-time voice chat translation (announced RDC 2025, limited release).
- **Automatic text-to-speech translation** (late 2026): TTS audio played in each player's language. Not shipped yet (unverified).
- Speech-to-Text API full release May 2026 (17 languages).

## Checklist
- [ ] ATC + "Use Translated Content" + languages on.
- [ ] No words in images; or per-language images.
- [ ] Dynamic text uses keys with `{1}` parameters; numbers formatted first.
- [ ] Names/codes/numbers set to stay untranslated.
- [ ] UI tested in German/Portuguese for overflow at phone size.
- [ ] Name, description, thumbnails translated for top languages.
- [ ] Product/pass/badge names translated in Creator Hub.

## Mistakes we've made / common mistakes
- Building strings at runtime with numbers: thousands of junk entries, nothing translated.
- Words drawn into button images: never translated.
- Labels sized exactly for English, cut off in Portuguese.
- Translator turning pet names or "Rebirth" into odd words; lock or disable for those labels.
- Forgetting `AutoLocalize` is true by default on every GuiObject, so player names get "translated".

## Sources
- [Automatic translation](https://create.roblox.com/docs/production/localization/automatic-translations)
- [Automatically translate dynamic content](https://create.roblox.com/docs/production/localization/auto-translate-dynamic-content)
- [Locale support for translations](https://devforum.roblox.com/t/locale-support-for-translations/4095306)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
- [Speech-to-Text API full release](https://devforum.roblox.com/t/full-release-speech-to-text-api/4357786)
- [In-experience text chat translations](https://devforum.roblox.com/t/in-experience-text-chat-translations/2823894)
- [Roblox user demographics 2025](https://techpoint.africa/guide/roblox-user-demographics/)
- [Regional pricing (Roblox newsroom)](https://about.roblox.com/newsroom/2025/04/roblox-launches-regional-pricing-for-in-experience-items)

## Seat notes (Localization, 2026-10-02)

Facts this seat already had. The guide above was already in the vault. This section does not replace it, and it adds no new stats.

- This seat specs player-facing words. Claude writes the code.
- Live game: +1 Anime Awakening. This seat does not yet have a string table or per-language copy for it.
- Player-facing text stays grade-3 readable.
- Titles stay homepage-simple: Steal An / Grow a / +1 / Hatch a, plus a short noun. About 3 to 4 words. Tiny glue words (a, an, to, for, +1). One clear verb, one clear noun. Not cute multi-word titles (do not use something like Bunny Hug Garden). No school themes. Ground titles in live charts, not invented clever names. See Core Fantasy and Naming Keywords.
- A game idea needs a core fantasy: the dream the player lives out, in one line.