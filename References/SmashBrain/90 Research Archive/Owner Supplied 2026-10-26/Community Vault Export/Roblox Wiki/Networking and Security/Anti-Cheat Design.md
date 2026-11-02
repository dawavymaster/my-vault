> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Anti-Cheat Design

A good anti-cheat is mostly secure game design plus a few server-side detectors, not a client script that "catches" exploits.

- **Layer 1, prevent**: [[Server Authority]], validated remotes, no secrets on the client.
- **Layer 2, detect**: server checks for movement ([[Speed and Fly Detection]]), impossible rates, [[Honeypot Remotes]].
- **Layer 3, respond**: correct silently, then kick, then ban for repeat or certain offenses. See [[Banning and Kicking Exploiters]].
- Use a strike/score system that decays over time to tolerate lag spikes.
- Log flags (to analytics or a webhook through a proxy) to tune thresholds before auto-banning.
- Client-side checks are easily removed; treat them as speed bumps. See [[Client-Side Anti-Cheat Limits]].
- Roblox runs its own platform anti-tamper (Hyperion/Byfron) on desktop, which raises the bar but does not secure your remotes.

## Links
[[Networking and Security]] · [[Exploits and Cheaters]] · [[Honeypot Remotes]] · [[Speed and Fly Detection]] · [[Banning and Kicking Exploiters]] · [[Server Sanity Checks]] · Analytics · [[Roblox Wiki]]
