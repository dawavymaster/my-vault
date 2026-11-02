> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Voice Enabled Check

> [!success] Released
> Checked 2026-10-22. [Voice Chat](https://create.roblox.com/docs/chat/voice-chat), [VoiceChatService](https://create.roblox.com/docs/reference/engine/classes/VoiceChatService), and [Add voice chat](https://create.roblox.com/docs/tutorials/use-case-tutorials/audio/add-voice-chat).

- Voice is for players who are at least 13 and age-verified. The guide says it is available to those users in a specific set of countries, and it does not list the countries. After verification, a 13+ user opts in from account Settings or from inside a voice-enabled game, then can use voice in any game that supports it.
- A place supports voice only when its maximum visitor count is 100 or less. New games at that cap have voice on by default for verified 13+ users. Servers already running with a higher cap do not support voice until you restart them.
- `VoiceChatService:IsVoiceEnabledForUserIdAsync(userId)` yields. It returns a boolean for whether that user has voice enabled. The HTTP call can throw, so wrap it. `false` only means voice is not enabled. The page does not split that into age, country, or opt-in.
- On the client, the method can check only the local player. On the server, it can check only players in that server.
- The voice chat guide says enabling Voice Chat is required for the speech-to-text API. That page does not mention `UseAudioApi`. The API switch stays on [[VoiceChatService Audio API]].

> [!warning] The pages do not use the same rule
> The guide's check section only shows a LocalScript, or a Script whose RunContext is Client. The class page also documents the server call, limited to players in that server. The guide tells users outside the supported countries to use ID verification. The tutorial says verification is a phone number or a government ID, depending on the country.

## Links
[[Policy and Safety]] · [[Voice Chat Policy]] · [[VoiceChatService Audio API]] · [[Age Estimation and ID Verification]] · [[Audio Speech to Text]] · [[Roblox Wiki]]
