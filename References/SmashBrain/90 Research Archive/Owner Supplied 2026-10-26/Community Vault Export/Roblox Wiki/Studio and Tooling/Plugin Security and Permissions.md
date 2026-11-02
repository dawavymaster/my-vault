> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Plugin Security and Permissions

Plugins run with higher privileges than game scripts, so Studio asks for permission before a plugin injects scripts or makes HTTP requests. Malicious plugins are a real source of backdoored games.

- **Script injection permission**: a plugin that creates or edits Scripts must be granted "Script Injection" in Manage Plugins. Deny it for plugins that have no reason to touch code.
- **HTTP permission**: Studio prompts per domain when a plugin calls [[HttpService]]. Approve only domains you recognize.
- **Plugin security context**: plugin and [[Command Bar]] code can use `PluginSecurity` APIs that game scripts cannot.
- **Red flags**:
  - Plugin asks for script injection but is "just a part tool".
  - Obfuscated source, `require(<number>)`, or `getfenv`.
  - Copycat names of popular plugins with few reviews.
- **If infected**: remove the plugin, then use [[Find All and Replace in Scripts]] to search every place for `require(` and unknown scripts; check [[Version History]] for when it appeared.
- **Gotchas**: one bad plugin can spread to every place you open, because it runs in all of them.
- Runtime sandboxing of models and toolbox scripts is a separate client beta, [[Script Capabilities]]. It is not this permission prompt.

## Links
[[Studio and Tooling]] | [[Script Capabilities]] | [[Roblox Wiki]] | [[Studio Plugins]] | [[Writing a Studio Plugin]] | [[Toolbox and Creator Store]] | [[Exploits and Cheaters]] | [[HttpService]]
