> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Publishing and Saving Places

Saving stores your place (locally or to Roblox); publishing makes that version the one players join. They are separate steps.

- **Save to File** (`.rbxl`): local backup, nothing on Roblox changes.
- **Save to Roblox**: uploads a new [[Version History|version]] editors can see, but the live game is unchanged.
- **Publish to Roblox** (Alt+P): uploads and makes it live. New servers use it; old servers keep running the old version.
- **Publish As**: pick an existing experience/place or create a new one. Easy way to accidentally overwrite the wrong game, so read the dialog.
- **Restart servers**: Creator Hub > experience > ... > Restart Servers for Updates (or "migrate to latest update") to move players to the new version.
- **Gotchas**:
  - Publishing needs the place to be owned by you or a group you can edit.
  - Each place in an experience publishes separately; publish all of them after shared changes. See [[Places vs Experiences (Universes)]].
  - Unpublished Team Create work is autosaved but not live.
- **Automate**: [[Open Cloud Place Publishing]] uploads an `.rbxl` from CI.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Version History]] | [[Places vs Experiences (Universes)]] | [[Open Cloud Place Publishing]] | [[Game Settings Security Options]] | [[Live Events and Updates]]
