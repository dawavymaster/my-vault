> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Age Estimation and ID Verification

Roblox checks age in two ways: facial age estimation (a selfie video) and government ID verification. These unlock features like voice chat, 17+ content and wider chat.

- **Facial age estimation:** run by the vendor Persona; images are deleted after processing. Gives an age group (under 9, 9-12, 13-15, 16-17, 18-20, 21+). Required for chat worldwide since 2026-01-07. Roblox may ask a user to redo it if behaviour suggests the age is wrong. (checked 2026-10, source: https://about.roblox.com/newsroom/2025/11/roblox-requires-age-checks-limits-minor-and-adult-chat)
- **ID verification:** a photo ID plus selfie (13+ can choose it instead of the face check); needed for Restricted ([[17+ Restricted Experiences]], now 18+) and to prove 18+. (checked 2026-10, source: https://create.roblox.com/docs/production/promotion/content-maturity)
- **What it unlocks:** [[Voice Chat Policy]] access, Restricted content, [[Trusted Connections]], less restricted chat.
- **For devs:** you cannot read a player's exact age. Use `PolicyService` and `TextChatService` permission checks, not guesses.
- **Gotcha:** never ask players their age, birthday or for photos in your game. That is PII collection. See [[Player Privacy and PII]].

## Links
[[Policy and Safety]] · [[Age Groups and Parental Controls]] · [[17+ Restricted Experiences]] · [[Voice Chat Policy]] · [[Player Privacy and PII]] · PolicyService · [[Roblox Wiki]]
