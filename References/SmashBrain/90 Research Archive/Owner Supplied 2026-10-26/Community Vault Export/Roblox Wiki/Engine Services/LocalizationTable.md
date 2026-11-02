> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LocalizationTable

> [!success] Released
> Checked 2026-10-22. [LocalizationTable](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable).

- `GetString(targetLocaleId, key)` is deprecated. The page says `GetTranslator` supersedes it. The call returns the translation for that language and key. A non-empty key must be unique in the table. The page publishes no key length.
- `SetEntry(key, targetLocaleId, text)` is deprecated. It sets `text` for that locale on the entry with that key, and it creates an entry with an empty source and context when the key is missing. When `targetLocaleId` matches `SourceLocaleId`, the entry's Source is also set to `text`.
- `SourceLocaleId` is the locale of the source strings, such as `en-us` or `es-es`. It defaults to `en-us` and it saves. `DevelopmentLanguage` is deprecated, and the page says `SourceLocaleId` supersedes it. If an entry has no translation for `SourceLocaleId`, Source is used as that translation.
- Changing a table replicates the whole table. The page does not say whether a cloud table overrides a local one.

> [!warning] The page uses two names for the same call
> `DevelopmentLanguage` says it is the default when `languageKey` is left off `GetString`. The `GetString` signature names that argument `targetLocaleId` and lists no default. The `SetEntry` deprecation line says `SetEntries` supersedes it. The method text also names `SetEntryValue` for one entry.

## Links
LocalizationService · Localization · [[Localization-Friendly UI]] · [[Localization Tools and Translation Portal]]
