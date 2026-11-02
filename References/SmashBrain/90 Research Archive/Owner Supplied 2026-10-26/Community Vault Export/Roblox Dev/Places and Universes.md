> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Places and Universes

> [!warning] Checked 2026-10-22
> [Create and publish experiences and places](https://create.roblox.com/docs/production/publishing/publish-experiences-and-places). [Place publishing](https://create.roblox.com/docs/cloud/guides/usage-place-publishing). [Places](https://create.roblox.com/docs/cloud/reference/features/places). [Universes](https://create.roblox.com/docs/cloud/reference/features/universes).

An experience is a universe. It can hold one place or several. Each place holds that area's environment, objects, and scripts.

- Players join through the start place. Until you add more places, that start place is the whole experience. The place-publishing guide calls it the user entry point. Other places are optional, and players reach them by teleport.
- The places API calls that role the root place and says each universe has exactly one. The publish guide calls it the start place and does not use the word root. These pages do not say the two names are different things.
- You cannot swap the start place in one step. Publish the intended place over the current start place. The universe's display name and description follow the root place's name and description.
- The place id and the universe id stay different even when the experience has only one place. A place can report no universe id when it is not in a universe.
- None of these pages publish a number of places per universe. Activating a universe, or setting its audience, can fail with "Creator already has the maximum number of places active." That error does not give the number. The 100 MB figure (104,857,600 bytes) is the size of one place file, not a count of places.

## Links

- [[Publishing and Live Ops]]
- [[Glossary]]
