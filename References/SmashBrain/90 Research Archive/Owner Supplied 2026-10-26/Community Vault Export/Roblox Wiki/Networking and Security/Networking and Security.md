> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Networking and Security

Hub for how Roblox splits work between server and clients, how data replicates, and how to keep a game safe from exploiters. Start with [[Client-Server Model]] and [[Server Authority]]. The 2026 engine mode is [[Server Authority Model]].

## Foundations
- [[Client-Server Model]]
- [[FilteringEnabled History]]
- [[Replication]]
- [[What Replicates to Clients]]
- [[Client Changes Do Not Replicate]]
- [[Script vs LocalScript vs ModuleScript]]
- [[Script Containers and Where Code Runs]]
- [[RunContext Property]]
- [[Parallel Luau Actors in Server Code]]

## Communication
- [[RemoteEvents]]
- [[RemoteFunctions]]
- [[InvokeClient Dangers]]
- [[UnreliableRemoteEvent]]
- [[Remote FireServer Budget]]
- [[BindableEvents and BindableFunctions]]
- [[Bindable Argument Copies]]
- [[Remote Payload Rules]]
- [[Cross-Server Communication]]

## Validating input
- [[Never Trust the Client]]
- [[Security Threat Model]]
- [[Server Authority]]
- [[Remote Argument Validation]]
- [[Type Checking Remote Arguments]]
- [[Rate Limiting Remotes]]
- [[Server Sanity Checks]]
- [[Distance Checks]]
- [[Client Triggered Instances]]
- [[Remote Broadcast Gate]]
- [[Cooldown Checks]]

## Physics and movement
- [[Server Authority Model]]
- [[Network Ownership of Parts]]
- [[Replication Focus]]
- [[Physics Exploits]]
- [[Movement Validation]]
- [[Speed and Fly Detection]]
- [[Teleport Detection]]
- [[Secure Place Access]]

## Exploits and anti-cheat
- [[Exploits and Cheaters]]
- [[Exploit Executors]]
- [[Remote Spy Tools]]
- [[Anti-Cheat Design]]
- [[Honeypot Remotes]]
- [[Banning and Kicking Exploiters]]
- [[Client-Side Anti-Cheat Limits]]

## Economy and data safety
- [[Server-Side Purchase Validation]]
- [[Secure Currency Handling]]
- [[DataStore Session Locking]]
- [[Data Duplication Bugs]]
- [[Trading Dupe Exploits]]

## Supply-chain and server security
- [[HTTP Request Security]]
- [[Open Cloud Request Budgets]]
- [[Secure Place Access]]
- [[Secrets in ServerStorage]]
- [[Backdoors in Free Models]]
- [[Script Capabilities]]
- [[require by Asset ID Risk]]
- [[LoadStringEnabled Risks]]

## Streaming
- StreamingEnabled
- [[Streaming Radius Settings]]
- [[Predictive Streaming]]
- [[Streaming Assemblies]]
- [[Stream Out Does Not Destroy]]
- [[Multiple Replication Foci]]
- [[ModelStreamingMode]]
- [[WaitForChild and Streaming]]

## Latency and performance
- [[Join Load and Replication Cost]]
- [[Network Bandwidth Budgets]]
- [[Replication Lag]]
- [[Client Prediction]]
- [[Latency Compensation]]
- [[Ping and GetNetworkPing]]
- [[Server Regions]]
- [[Server Size and MaxPlayers]]

## Links
[[Roblox Wiki]] · Roblox Dev Index · Build a Nest · DataStoreService · MarketplaceService · [[Luau]]
