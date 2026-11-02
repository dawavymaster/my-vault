> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Age Groups and Parental Controls

Roblox treats players differently by age band, and parents can tighten settings from a linked parent account. Your game must work for the youngest players it is rated for.

- **Under 13:** stricter chat filter, no direct messages outside experiences by default, STALE? ~~no ads~~ (since 2026-05-04 under-13 users can see contextual, direct-sold ads only; no rewarded ads, no programmatic ads, no food/cosmetics/pharma/finance ads; checked 2026-10, source: https://devforum.roblox.com/t/new-advertising-policies-standards/4527365), and limited to lower maturity labels unless a parent allows more.
- STALE? ~~**Under 9:** by default only Minimal and Mild experiences.~~ Now: age-based accounts. Roblox Kids (5-8) sees Minimal and Mild; Roblox Select (9-15) sees up to Moderate; Roblox (16+) sees all but Restricted (18+ ID). Players who are not age-checked only get Minimal/Mild and no chat. (checked 2026-10, source: https://create.roblox.com/docs/production/promotion/content-maturity)
- **13+:** standard filter, more social features; voice and [[Trusted Connections]] need age checks.
- **Age-checked chat:** every user must age-check (facial age estimation, or ID for 13+) to chat. Started Dec 2025 in Australia, New Zealand and the Netherlands, then global from 2026-01-07. Six chat age groups: under 9, 9-12, 13-15, 16-17, 18-20, 21+. Chat works only with similar groups (Trusted Connections aside). Chat is off for under-9 unless a parent consents. See [[Age Estimation and ID Verification]]. (checked 2026-10, source: https://about.roblox.com/newsroom/2025/11/roblox-requires-age-checks-limits-minor-and-adult-chat)
- **Parental controls:** spending limits, screen time, chat on/off, maturity limit, friend list view.
- **For devs:** never assume chat or purchases are available; handle `false` from PolicyService and chat permission checks.

## Links
[[Policy and Safety]] · [[Age Estimation and ID Verification]] · [[Content Maturity Labels]] · [[COPPA and Child Privacy]] · [[Safety by Design for Kids]] · [[Players Service]] · [[Roblox Wiki]]
