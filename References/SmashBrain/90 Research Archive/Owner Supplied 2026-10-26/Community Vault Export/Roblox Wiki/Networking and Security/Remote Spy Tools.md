> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Remote Spy Tools

A "remote spy" is an exploit-side tool that logs every remote a client fires and receives, with arguments, so cheaters can copy and replay them.

- Means remote names, argument shapes, and timing are public to attackers. Obfuscated names do not help.
- If replaying "AddCoins(1000)" works, your remote design is broken. Remotes should express intent, not results.
- Encrypting or "signing" args from the client gives no security; the key lives on the client.
- Defense is server-side: validate, rate limit, check state.
- Fake remotes that legit code never fires make good [[Honeypot Remotes]].

## Links
[[Networking and Security]] · [[Exploit Executors]] · [[Exploits and Cheaters]] · [[Remote Argument Validation]] · [[Honeypot Remotes]] · [[RemoteEvents]] · [[Roblox Wiki]]
