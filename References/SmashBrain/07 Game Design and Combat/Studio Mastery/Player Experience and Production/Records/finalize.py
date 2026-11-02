from author import D,R
import json,re,hashlib
from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import quote,unquote

NOW=datetime.now(timezone.utc).isoformat()
START='2026-10-25T12:31:21+00:00'
SESSION_ID='session007'
sources=[
('S01','Riot Games — The State of Hit Registration','2020-08-06','https://playvalorant.com/en-gb/news/dev/the-state-of-hit-registration/','Main article body read; hit correctness, clarity and client presentation discussion.','primary-article-text-read'),
('S02','Riot Games — Quick Gameplay Thoughts May 14','2021-05-14','https://www.leagueoflegends.com/en-gb/news/dev/quick-gameplay-thoughts-may-14/','Main article body read; counterplay design discussion.','primary-article-text-read'),
('S03','Riot Games — Champion Insights Sett','2020-01-14','https://www.leagueoflegends.com/en-sg/news/dev/champion-insights-sett/','Main article body read; images not visually inspected.','primary-article-text-read'),
('S04','Thomas Grip — 9 Years 9 Lessons on Horror','2019-10-15','https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html','Main essay read, including later lessons; comments and embedded media not reviewed.','developer-authored-essay-text-read'),
('S05','Team Asobi — A Unified Vision for Fun','2024-09-09','https://blog.playstation.com/2024/09/09/astro-bot-how-team-asobi-created-a-unified-vision-for-fun/','Main developer interview read; embedded media not viewed.','primary-developer-interview-text-read'),
('S06','Mediatonic — Fall Guys Creative Mode','2023-05-10','https://news.xbox.com/en-us/2023/05/10/fall-guys-creative-mode/','Main interview with lead designer Miguel Rafael read; launch-era evidence, no embedded video viewed.','primary-developer-interview-text-read'),
('S07','Housemarque — Unpacking Returnals UX Design','2021-05-11','https://blog.playstation.com/2021/05/11/unpacking-returnals-ux-design-gameplay-first-ui-retro-futuristic-tech-and-accessibility/','Main Johannes Koski article read; images and audio not reviewed.','primary-developer-article-text-read'),
('S08','Nintendo — Ask the Developer Splatoon 3 Part 2','2022-09-07','https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-7-splatoon-3-part-2/','Main Part 2 interview body read; no gameplay or retention data independently inspected.','primary-developer-interview-text-read'),
('S09','Naughty Dog — The Last of Us Part II Accessibility Features','2020-06-09','https://www.naughtydog.com/blog/the_last_of_us_part_ii_accessibility_features_detailed','Main feature account read through configuration and assistance sections; embedded videos and audio not reviewed.','primary-feature-account-text-read'),
('S10','Housemarque and Capcom — PS5 3D Audio Implementation','2021-05-10','https://blog.playstation.com/2021/05/10/ps5s-3d-audio-returnal-resident-evil-village-creators-detail-tempest-implementation/','Main developer interview read after retry; no audio listened and no Roblox technology equivalence established.','primary-developer-interview-text-read'),
('S11','Bungie — This Week in Destiny May 2 2024','2024-05-02','https://www.bungie.net/7/en/News/article/twid-05-02-2024','PvP Map Pack Launch section read in full; later sandbox economy section also read but not used as the study anchor. One official Eventide Labs callout diagram viewed at 2048x1152 from the 3840x2160 original. Linked walkthrough not watched; map not played.','primary-studio-article-and-one-diagram-reviewed'),
('S12','Michael Booth Valve — The AI Systems of Left 4 Dead','2009','https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf','Extracted slide text read, focused on PDF pages 52–82 and 92 (one-based) for replayability and pacing. No slide-image analysis, talk playback or gameplay viewing. First Akamai URL timed out; official Steam CDN Fastly copy succeeded.','primary-presentation-focused-text-read'),
('S13','Samuel Justice and Kpow — SOMA Behind the Sound','2015-09-17','https://frictionalgames.com/2015-09-soma-behind-the-sound/','Main article body read, including acoustic environment, dialogue and production commentary. No SoundCloud audio, embedded recording video or game audio reviewed.','primary-production-article-text-read'),
('S14','Riot Games — How the VALORANT Arsenal Was Built','2020-05-12','https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/','Main article body read. One existing vault muzzle-flash concept sheet inspected again at 1920x1080; byte-identical temporary copy removed; no footage, firing cadence or audio inspected.','primary-production-article-and-one-concept-sheet-reviewed'),
('S15','Josef Fares — Introducing It Takes Two','2020-12-10','https://blog.playstation.com/2020/12/10/introducing-it-takes-two-the-wildest-co-op-ride-of-your-life/','Main developer introduction read. Creative intent, not measured player-learning evidence. Embedded trailer not viewed.','primary-developer-article-text-read'),
('S16','Turn 10 — Forza Motorsport Accessibility Features','2023-04-27','https://news.xbox.com/en-us/2023/04/27/forza-motorsport-accessibility-features-blind-driving/','Main account read including informational audio, blind driving assistance and one-touch driving. Demonstration not watched or heard; no player or driving test.','primary-studio-feature-account-text-read'),
('S17','Tango Gameworks — Hi-Fi Rush Oral History','2023-10-04','https://news.xbox.com/en-us/2023/10/04/hi-fi-rush-exclusive-oral-history/','Focused interview sections read: beginnings and prototype, team formation, score, art, gameplay, director and development. No soundtrack, embedded video or gameplay reviewed.','primary-developer-interview-focused-text-read'),
('S18','Innersloth — The Future of Among Us','historical devlog; exact timestamp not verified','https://innersloth.itch.io/among-us/devlog/181107/the-future-of-among-us','Developer body read. Comments not used as research or prevalence evidence; no footage viewed. Historical production decisions do not establish current server state.','primary-developer-devlog-text-read'),
('S19','Microsoft — Globalization','updated 2026-08-29','https://learn.microsoft.com/en-us/windows/apps/design/globalizing/globalizing-portal','Main guidance body read, including localizable resources, text length, reading order and language/region distinctions. Windows guidance used as design precedent, not Roblox API evidence.','official-guidance-text-read'),
('S20','Bungie — Destiny 2 Known Localization Issues','undated page; individual issue dates not established','https://help.bungie.net/hc/en-us/articles/360048722292-Destiny-2-Known-Localization-Issues','Full issue-list body read. Documented failure categories only; no assertion that historical listed issues remain reproducible or that a current client was tested.','official-support-record-text-read'),
('S21','David Candland Bungie — Tenacious Design and the Interface of Destiny','2016','https://media.gdcvault.com/gdc2016/Presentations/Candland_David_Tenacious_Design_and.pdf','Web extraction rejected content size; direct official PDF download succeeded. Focused extracted text read on PDF pages 41–51 (one-based), plus introduction pages 1–3 and section heading page 40; page 45 rendered at 1600x900 and directly inspected. Other deck pages and talk not reviewed.','primary-presentation-focused-text-and-one-page-reviewed'),
('S22','Nintendo — Super Mario Bros. Wonder Ask the Developer Part 3','2023-10-17','https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-3/','Interview body read, including course choice, challenge, badges and cross-discipline development. One official course-selection still directly inspected at 1626x915. Its web image fetch failed, then direct official download succeeded; linked gameplay not reviewed.','primary-developer-interview-and-one-still-reviewed'),
('S23','Nintendo — Super Mario Bros. Wonder Ask the Developer Part 4','2023-10-17','https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-4/','Interview body read through closing developer comments. Online and local interaction intent are historical examples; no multiplayer session or embedded media reviewed.','primary-developer-interview-text-read'),
('S24','ArenaNet — Reimagining Progression The Mastery System','Heart of Thorns launch-era account; exact date not exposed in fetched body','https://www.guildwars2.com/en/news/reimagining-progression-the-mastery-system/','Full main article body read, including account progression, regions and world interactions. No game or progression economy tested.','primary-studio-design-account-text-read'),
('S25','Roblox — Retention','undated current documentation accessed 2026-10-25','https://create.roblox.com/docs/production/analytics/retention','Main documentation body read. One official cohort-example image directly viewed at 1600x596; it is illustrative documentation, not user analytics. Embedded videos not viewed; account not accessed.','official-platform-guidance-and-one-diagram-reviewed'),
('S26','Roblox — Funnel Events','undated current documentation accessed 2026-10-25','https://create.roblox.com/docs/production/analytics/funnel-events','Main guidance read, focused on step semantics, session attribution, skipped/repeated steps, filtering and modification. Code examples read as documentation only, not executed or copied into the game.','official-platform-guidance-text-read'),
('S27','Microsoft — Xbox Accessibility Guideline 107 Input','updated 2026-03-04','https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107','Focused overview, scoping, speed/complexity/duration, remapping, input alternatives and selected mobile guidance read. No example video, image, device or access session reviewed. Source text was accessible despite generic sign-in boilerplate.','official-accessibility-guidance-focused-text-read'),
('S28','Valve — Steam Playtest Documentation','undated current documentation accessed 2026-10-25','https://partner.steamgames.com/doc/features/playtest','Focused main body sections read: overview, setup, admission, ending/reopening and signup type; later key-distribution text also accessed but not used as the anchor. No Steam account, app or test created.','official-platform-production-guidance-focused-text-read'),
('S29','Anthropic — Effective Context Engineering for AI Agents','2025-09-29','https://www.anthropic.com/research/effective-context-engineering-for-ai-agents','Main article body read through conclusion and acknowledgements, including retrieval and long-horizon techniques. No claimed efficiency benchmark, configuration change or tool installation.','primary-engineering-article-text-read'),
('S30','Supergiant Games — Hades FAQ','published 2018-12-07; updated 2025-07-16','https://www.supergiantgames.com/blog/hades-faq/','Main FAQ body read, including repeated runs, difficulty, progression, narrative and Early Access. Embedded media not watched or heard; no game run or mode tested.','primary-studio-feature-account-text-read'),
('C01','r/robloxgamedev — Player retention issues','displayed three days ago on 2026-10-25; exact timestamp not verified','https://www.reddit.com/r/robloxgamedev/comments/1xcbr2g/player_retention_issues/','Original post, visible difficulty/reward suggestion and author follow-up read. Unverified anecdote only; game and reported telemetry not inspected. Platform measurement semantics are corroborated by S25/S26, but the causal claim is not corroborated.','community-post-and-comments-read-unverified'),
('S31','Lydia Zanotti Riot — The Art of VALORANT Map Environments','2020-11-16','https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/','Full main article body read. Embedded illustrations and footage not reviewed; engine-specific implementation claims not transferred to Roblox.','primary-production-article-text-read'),
('S32','Riot — Lotus Unearthing VALORANTs Lost City','2023-01-26','https://playvalorant.com/en-gb/news/dev/lotus-unearthing-valorant-s-lost-city/','Full main article body read. One official door concept viewed at 1555x875. No door motion, game session or embedded trailer reviewed.','primary-production-article-and-one-concept-reviewed'),
('S33','Joanna Wang Sucker Punch — Crafting the World of Tsushima','2020-07-09','https://blog.playstation.com/2020/07/09/crafting-the-world-of-tsushima/','Main article body reread; source already used in earlier Art and World Production biome/environment notes. One official featured still newly inspected at 1088x612. Embedded animated examples not reviewed.','reused-primary-source-reread-and-one-new-still-reviewed'),
('S34','Thomas Grip Frictional — Amnesia The Bunker Launches June 6','2023-06-01','https://blog.playstation.com/2023/06/01/amnesia-the-bunker-launches-june-6/','Main article body read. First frame only of its officially embedded administration-room GIF inspected at 480x270; container has 98 frames, with remaining frames not reviewed. No continuous playback or audio. Web image tool rejected GIF content type; direct official embedded URL download succeeded.','primary-developer-article-and-one-sampled-frame-reviewed'),
('S35','thatgamecompany — Sky Update 33.5','2026-05-26; page also contains June 15 addendum','https://thatgamecompany.helpshift.com/hc/en/17-sky-children-of-the-light/faq/1450-update-33-5---may-26th-2026/','Main patch-note body read with focus on Aviary location and arrival changes. Historical change record, not player-preference evidence or current-client verification. Video not viewed.','official-studio-patch-record-text-read'),
('S36','Chris Carney and Salvatore Garrozzo Riot — The Creation of Split','2020-06-17','https://playvalorant.com/en-us/news/dev/the-creation-of-split/','Full main article body read. Official gallery images labeled Split Version 2 and Split Version 4 inspected at 1190x944 and 971x971; labels verified in official page HTML. No map played or travel measurements made.','primary-design-article-and-two-diagrams-reviewed'),
('S37','Anthropic — Demystifying Evals for AI Agents','2026-01-09','https://www.anthropic.com/research/demystifying-evals-for-ai-agents','Relevant body sections read: evaluation structure, grader types, capability/regression distinction, research and computer-use agents, task/harness/grader design, maintenance and complementary evidence. Images not reviewed; no Claude trial or model benchmark executed.','primary-engineering-focused-text-read'),
('S38','Riot Games — VALORANT Patch Notes 6.11','2023-06-06','https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-6-11/','Relevant Pearl map-update body read. Official B Site Screen before/after images inspected at 1920x1080; filenames and ordering verified in the official page HTML. No client behavior, collision, penetration or balance measured.','official-patch-record-and-two-stills-reviewed'),
('S39','StrangePan and Lou Wube — Friday Facts 412','2024-05-24','https://www.factorio.com/blog/post/fff-412','Full main body read, including undo scope and latency-related one-time effects. One official undo tooltip still inspected; embedded demonstrations not played or heard.','primary-production-text-and-one-ui-still-reviewed'),
('S40','kovarex and Klonan Wube — Friday Facts 400','2024-03-01','https://www.factorio.com/blog/post/fff-400','Full main body read on search, pins and alert overview. One official alert-overview still inspected; embedded video not viewed and interface not operated.','primary-production-text-and-one-ui-still-reviewed'),
('S41','Jakob Schmid — COCOON Game Audio Playthrough','2023-11-23','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','Web fetch timed out; direct presenter-hosted download succeeded. All extracted text of 24 slides read; pages 12 and 22 rendered and inspected. No linked demo, talk or audio listened to; no synthesis system tested.','primary-presentation-text-and-two-slides-reviewed'),
('S42','Obsidian Entertainment — Pentiment Features and Accessibility','undated official page accessed 2026-10-25','https://pentiment.obsidian.net/','Relevant main feature/accessibility body read, including platform narration caveat. Official Easy Read Fonts settings still inspected. No settings operated, narration heard or platform implementation tested.','official-feature-text-and-one-ui-still-reviewed'),
('S43','Matthew Davis Subset Games — Into the Breach Design Postmortem','2019','https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf','Direct PDF download returned 403; web extraction exposed the 49-page deck text, which was read with focus on combat and UI constraints. Screenshot request did not deliver visible pixels for analysis. No slide image, talk or gameplay reviewed; no local PDF retained.','primary-presentation-text-read-only'),
('S44','Ella van Dyck — Unpacking Foley Portfolio Account','undated portfolio accessed 2026-10-25','https://ellavandyck.com/portfolio/unpacking/','Full project account body read. First-person description of Foley recording and editing; linked trailers and audio not played.','primary-practitioner-account-text-read'),
('S45','Emily Hummel Witch Beam — Unpacking Sound and Design','2022-07-28','https://witchbeam.com.au/2022/07/28/taking-a-deep-dive-into-unpackings-sound-design/','Full main studio post read. Linked YouTube, TikTok, podcast and demonstrations remain metadata discovery only; no audio or footage reviewed.','primary-studio-post-text-read'),
('S46','Justin Ma interview — Road to the IGF Into the Breach','2018-02-23','https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-','Main developer interview questions and answers read through closing response. Direct developer testimony hosted by an outlet; not treated as measured player outcomes. Images and footage not reviewed.','primary-developer-interview-text-read'),
('C02','r/factorio — Enlarged UI clips production information','displayed three months ago on 2026-10-25; exact timestamp not verified','https://www.reddit.com/r/factorio/comments/1unr0bc/using_ui_at_175_cuts_off_building_production/','Original post and selected visible replies read. Unverified self-reported impairment, clipping and suggested fixes; image, client, version and fixes not independently inspected. Used only as a concrete investigation scenario; S47 corroborates a historical feature, not this report-specific fix.','community-report-and-selected-comments-read-unverified'),
('S47','Wube Factorio Staff — Version 2.0.44 Release Notes','2025-04-07','https://forums.factorio.com/viewtopic.php?t=128050','Staff release post read, with focus on tall docked tooltip scrolling and UI changes. This corroborates historical feature availability, not the Reddit reporter’s configuration, fix or current client behavior. Forum replies are not treated as technical authority.','primary-staff-release-record-text-read'),
('S48','Microsoft — Xbox Accessibility Guideline 101 Text Display','updated 2026-03-04','https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101','Relevant text-display guidance read, including measurement, important UI contexts, scaling, icons, font style and spacing. Example images not visually inspected. Guidance is not a compliance finding or authority to override owner-approved SMASH settings.','official-guidance-focused-text-read'),
('S49', 'Nintendo — Kirby and the Forgotten Land Ask the Developer Part 2', '2022-03-24', 'https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-4-kirby-and-the-forgotten-land-part-2/', 'Main interview body read. One official platform/edge-cue still directly inspected at 1626x915; no attack, landing, camera movement or gameplay tested. Web image retrieval failed, but direct official asset download succeeded.', 'primary-developer-interview-and-one-still-reviewed'),
('S50', 'Felix Garczynski Sloclap — How Sifus Kung Fu Combat Works', '2021-11-18', 'https://blog.playstation.com/2021/11/18/how-sifus-kung-fu-combat-works/', 'Full main studio article read. Embedded trailer, gameplay, animation and audio not reviewed. Design intentions are not measured player outcomes.', 'primary-studio-design-account-text-read'),
('S51', 'Ghost Ship Games — Studio AMA selected production exchanges', 'Historical AMA displayed about seven years old; exact publication timestamp not independently verified', 'https://www.reddit.com/r/DeepRockGalactic/comments/fas22v/ama_we_are_ghost_ship_games_we_made_a_game_with/', 'Selected exchanges read: class expansion, traversal tools, procedural-room work, co-op focus, contextual communication, content prioritization and the staff reply about teaching/cooperative rewards. Accounts are presented as studio staff in this AMA; identity was not independently audited. Historical testimony, not current plans. Thread not read in full; no media reviewed.', 'primary-presented-staff-testimony-selected-text-read'),
('S52', 'Oskar Larsson Frictional — The Bunker Halloween Update', '2023-10-25; page also displays 2024-08-23', 'https://frictionalgames.com/2023-10-amnesia-the-bunker-halloween-update-launch/', 'Main announcement and full displayed patch list read. No game mode, trailer, update or client tested. Historical fixes do not establish present behavior.', 'official-studio-update-and-patch-record-text-read'),
('S53', 'Nintendo — Pikmin 4 Ask the Developer Part 2', '2023-07-18', 'https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-10-pikmin-4-part-2/', 'Full main interview body read, including control barriers, strategy, partner design, challenges, retries and developer testing comments. No embedded gameplay or test data independently inspected.', 'primary-developer-interview-text-read'),
('S54', 'Supergiant — Hades June 2020 Roadmap and selected patch sections', 'June 2020 roadmap and adjacent 2020–2021 historical archive', 'https://www.supergiantgames.com/blog/5/', 'Focused official archive body read: June 2020 development roadmap and selected patch sections around versions 045–047 and post-launch fixes. Archive not read exhaustively; embedded media not viewed. Standalone guessed article routes failed and were not used.', 'primary-studio-roadmap-and-selected-release-record-text-read'),
('S55', 'Victoria T Innersloth — New Roles and Cosmicubes', '2021-11-09', 'https://www.innersloth.com/new-roles-cosmicubes-out-now-emergency-meeting-33/', 'Full main update body read. Officially embedded role-settings still directly inspected at 1600x900; values describe that pictured configuration only. No interface operated, probability behavior tested, trailer viewed or current client checked.', 'primary-studio-update-and-one-settings-still-reviewed'),
('S56', 'Greg Kasavin interview — Escaping the Underworld', '2020-10-14', 'https://www.gamedaily.biz/escaping-the-underworld-supergiants-greg-kasavin-on-the-development-and-success-of-hades/', 'Main interview body read, focusing on direct developer testimony about planning, feedback, narrative and stopping points. Outlet narration and sales claims are not adopted as research findings. No player data, gameplay or images inspected.', 'primary-developer-interview-text-read'),
('C03', 'r/DeepRockGalactic — Shared supplies and extraction disagreement report', 'historical reply in the same AMA; exact reply timestamp not independently extracted', 'https://www.reddit.com/r/DeepRockGalactic/comments/fas22v/ama_we_are_ghost_ship_games_we_made_a_game_with/', 'One selected participant report describes shared-supply consumption, extraction timing and differing group goals. Self-report, prevalence and suggested fixes remain unverified. Same page as S51 but a separate evidence class, not an additional distinct page read.', 'community-report-selected-text-read-unverified'),
('S57', 'Adam Robinson-Yu — Crafting a Tiny Open World', '2021-08-05', 'https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/', 'Full creator-authored article body read: experiential intention, off-path pacing, writing, readable visual style and music collaboration. Embedded clips, images and audio not reviewed. Separate GDC talk page redirected to maintenance; talk not viewed and slides not accessed.', 'primary-creator-production-account-text-read'),
('S58', 'Joe Lansford and Brian Yam Riot — Controlled Ruptures Making Fracture', '2021-10-07', 'https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/', 'Full main article body read. Two official images directly inspected: early layout and side-section concept. The latter is not the separately discussed dollhouse image. No gameplay, rotation timings or map collision tested.', 'primary-studio-article-and-two-images-reviewed'),
('S59', 'Joe Simas Riot — Deep Dive Into Icebox 4.04 Changes', '2022-03-02', 'https://playvalorant.com/en-us/news/game-updates/deep-dive-into-icebox-4-04-changes/', 'Full main article body read. Two official approach stills directly inspected; different viewpoints, not a verified matched before/after pair. No gameplay, distances, collision or utility behavior tested.', 'primary-studio-article-and-two-stills-reviewed'),
('S60', 'Mikael Hedberg Frictional — Writer', '2014-03-07; page also displays 2023-10-10', 'https://frictionalgames.com/2014-03-mikael-hedberg-writer/', 'Main autobiographical and production body read, focused on What do I do and functional narrative dependencies. Illustrations, performances and linked media not reviewed. Historical workflow testimony.', 'primary-practitioner-production-account-text-read'),
('S61', 'Ana Barbuta Guerrilla — Horizon Zero Dawn An Open World QA Case Study', '2018-03-23', 'https://www.guerrilla-games.com/read/horizon-zero-dawn-an-open-world-qa-case-study', 'Official abstract and all extracted text of the 40-slide linked presentation read; selected speaker notes for slides 21,22,27,28,32–37 read. One embedded charter screenshot directly inspected. An extracted Decima logo was seen but excluded from substantive image totals. Embedded videos not viewed. The 661093284-byte original PPTX was discarded after small text/image evidence extracts and its receipt were retained; no unreviewed bulk counted as footage.', 'primary-presentation-text-focused-notes-and-one-embedded-still-reviewed'),
('S62', 'Thomas Grip — Planning The Core Reason Why Gameplay Feels Good', '2017-05; exact day not independently verified', 'https://frictionalgames.com/2017-05-planning-the-core-reason-why-gameplay-feels-good/', 'Focused game-design retrospective section read, including Amnesia/SOMA comparison and interconnected puzzles. Earlier planning discussion also accessed; evolutionary and psychological assertions were not independently checked and are not adopted as scientific findings. Embedded images and media not reviewed.', 'primary-developer-essay-focused-text-read'),
('S63', 'Valve — Enemy Spotted', '2020-06-10', 'https://blog.counter-strike.net/pt-br/2020/06/30482/', 'Full main English article body read on the official locale URL. Historical character visibility account only; comparison media not inspected, no current Counter-Strike feature assertion, no Roblox rendering equivalence or runtime test.', 'primary-studio-production-account-text-read'),
]
blocked=[
dict(id='B01',title='Overwatch Weekly Recall Animation Station',url='https://overwatch.blizzard.com/en-us/news/24239492/weekly-recall-animation-station/',status='metadata-discovery-only',failure='Body open returned HTTP 403; not used as substantive evidence.'),
dict(id='B02',title='Control Resonant art design and technology interview',url='https://blog.playstation.com/2026/09/29/how-control-resonants-art-design-and-tech-shaped-its-bosses-paranaturally-twisted-manhattan-and-more',status='metadata-discovery-only',failure='Body fetch timed out; not used as substantive evidence.'),
dict(id='B03',title='John Stvan companion portfolio candidate',url='https://johnstvan.com/companionv1',status='metadata-discovery-only',failure='Direct body open returned 404 despite search discovery; not used as substantive evidence.'),
dict(id='B04',title='Bungie Fireteam Finder Beta First Look',url='https://www.bungie.net/7/en/News/article/fireteam_finder_beta_preview',status='metadata-discovery-only',failure='Two web body opens timed out; direct HTTP fallback returned a 1301-byte JavaScript app shell, not the article body. Search discovery not promoted into substantive evidence.'),
dict(id='B05',title='Sky Build Together With Season of Revival',url='https://www.thatskygame.com/news/build-together-with-season-of-revival/',status='metadata-discovery-only',failure='Official URL returned 404. Reposts and search snippets were discovery only; later official patch notes provide the separate S35 anchor.'),
dict(id='B06',title='Jeff van Dyck Audiokinetic Unpacking Foley article',url='https://www.audiokinetic.com/en/blog/unpacking-the-fun-behind-the-foley/',status='metadata-discovery-only',failure='Body returned 403; no substantive claims drawn from it. Separate practitioner and studio accounts are S44/S45.'),
{'id': 'B07', 'title': 'Adam Robinson-Yu — A Short Hike GDC Postmortem', 'url': 'https://gdcvault.com/play/1028679/Independent-Games-Summit-Crafting-A', 'status': 'metadata-discovery-only', 'failure': 'Both web and direct HTTP access redirected to the official GDC Vault maintenance page. Talk and slides not reviewed; source S57 is a separately read creator article, not a substitute claim of watching the talk.'},
]
entries=[json.loads(p.read_text(encoding='utf-8')) for p in sorted(R.glob('[0-9][0-9].json'))]
byid={e['id']:e for e in entries}
summaries={
1:'Separate outcome correctness from observer comprehension; diagnose contact, confirmation and attribution failures.',
2:'Map visible response opportunities and distinguish an unknown response from one that is too difficult to execute.',
3:'Turn a character fantasy into a few playable promises and expose interchangeable moveset design.',
4:'Preserve control clarity while designing deliberate uncertainty, agency and tension in horror.',
5:'Align visual affordances with interaction, physics and viewing-distance obligations.',
6:'Test whether a trend or meme premise contains a replayable social decision underneath its presentation.',
7:'Evaluate unassisted transfer after teaching, with coaching and device context recorded.',
8:'Design mastery, expression and discovery reasons to return while respecting time away.',
9:'Build decision hierarchy inside the approved UI style and test meaningful information states.',
10:'Assign sounds information jobs, test overlap and separate listening evidence from documentation.',
11:'Preserve essential meaning across access needs while reviewing competitive implications separately.',
12:'Review art and animation with comparable evidence, independent gates and bounded revisions.',
13:'Test arena routes by opportunity, exposure, commitment and exit cost across movement profiles.',
14:'Distinguish repetition, pacing and strategy failures; evaluate variation with reproducible cases.',
15:'Specify acoustic identity, source ownership and boundaries before evaluating horror atmosphere.',
16:'Compare weapon readiness with animation, audio and UI meaning across action-state boundaries.',
17:'Teach cooperative roles through information, action, consequences and partner opportunity.',
18:'Distinguish informational assistance, transformed inputs and automated control in racing or simulation.',
19:'Separate input acceptance, beat judgment, impact and recovery in rhythm action or musical cinematics.',
20:'Budget integration, reliability and learning alongside content growth in social and trend games.',
21:'Review localized meaning, rendered layout and language-switch behavior as separate acceptance dimensions.',
22:'Deliver sound families with events, ownership, variants, cancellation and listening-review contracts.',
23:'Separate information, execution, simultaneous demands and failure cost before revising a difficulty ramp.',
24:'Define social presence, invitation, commitment and departure through explicit interaction rights.',
25:'Classify progression rewards by enabled decisions, competitive consequences and maintenance obligations.',
26:'Check cohort age, step filling and device attribution before explaining a reported drop-off.',
27:'Evaluate overlapping input demands and recovery across complete device-specific play sequences.',
28:'Give external testing a bounded question, candidate identity, participant limits and ending contract.',
29:'Route Claude toward missing evidence with compact task receipts, preserving acceptance and current constraints.',
30:'Review what a setback removes, retains, teaches and offers before the next meaningful decision.',
31:'Preserve movement, visibility and camera promises when finished art replaces an accepted blockout.',
32:'Specify changing route connectivity, occupancy and observer knowledge as encounter states.',
33:'Separate landmark recognition, orientation, invitation and access using actual visual evidence.',
34:'Trace outward and return horror routes across legal resource states without inventing tension results.',
35:'Place hub activities by purposeful adjacency, visitor intention and voluntary lingering.',
36:'Separate travel, sight and threat relationships when making powerful positions contestable.',
37:'Design fair Claude tasks that grade delivered outcomes and evidence scope, with honest efficiency comparisons.',
38:'Review cover through arrival, observation, commitment, repositioning and withdrawal rather than one concealment view.',
39:'Specify reversal scope, side effects, previews and changed-context conflicts before adding undo.',
40:'Separate incident state, notification, acknowledgement and resolution while preserving actionable context.',
41:'Distinguish duplicate acceptance, duplicate presentation and overlapping ownership before smoothing feedback.',
42:'Give puzzle cues stable meanings and preserve thinking time; separate listening needs from synthesis ambition.',
43:'Separate literal text, speaker identity and expressive treatment across reading alternatives.',
44:'State forecast assumptions and distinguish intent, conditional consequence and committed outcome.',
45:'Build tactile Foley families around meaningful object, action and surface distinctions with bounded variation.',
46:'Review combined access settings through complete actions, application, cancellation and restoration.',
47:'Separate screen-space appearance, authoritative outcomes and genre-appropriate assistance before revising competitive mechanics.',
48:'Review overlapping threat demands and response conflicts rather than approving enemies independently.',
49:'Specify shared-resource authority, notice, reversibility and role-absence behavior under real disagreement.',
50:'Record challenge configuration and continuation boundaries before attributing replay value or difficulty.',
51:'Expose optional mastery attempts inside ordinary play while separating control burden from strategic learning.',
52:'Converge a release around dependencies and completion obligations rather than accumulating visible features.',
53:'Re-teach changed inferences to returning players and review nondefault social-game configurations.',
54:'Make commitment, completion, optional continuation and departure understandable without pressure.',
55:'Review multi-front pressure through detection, commitment, retreat and re-entry without rewriting approved movement.',
56:'Preserve regional identity across player-height views, reverse approaches and reduced color information.',
57:'Sequence newly exposed and continuing angle checks rather than counting decorative geometry.',
58:'Evaluate ability influence, visible boundaries and environmental openings as one location-specific contract.',
59:'Connect required action clues to world meaning and maintain knowledge dependencies when routes change.',
60:'Interpret spatial coverage by revision, opportunity and state rather than path density alone.',
61:'Turn encounter uncertainty into a bounded exploratory charter with scoped results and an owned follow-up.',
62:'Make exploration support coherent plan revision instead of assuming compulsory room clearing is engaging.',


}

for e in entries:
    p=D/e['file'];t=p.read_text(encoding='utf-8')
    # Keep one project-required Related line, with precise peers rather than dense arbitrary links.
    links=['[Track index](INDEX.md)','[Source ledger](SOURCES.md)']
    links += [f"[{byid[i]['title']}]({quote(byid[i]['file'])})" for i in e['peer_ids']]
    t=re.sub(r'^Related:.*$', 'Related: '+', '.join(links),t,flags=re.M)
    if e['id'] in (13,16,21,23,26,32,33,36,38,39,40,42,43,47,53,55,56,57,61):
        e['still_images_viewed']=2 if e['id'] in (36,38,42,57) else 1
        e['evidence']='primary source text read and one official reference image/page viewed; original adaptation proposed'
        t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment')
        if e['id']==36:
            e['evidence']='primary source text read and two official historical map diagrams viewed; original adaptation proposed'
            t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-two-map-diagrams-with-original-proposed-experiment')
        if e['id']==38:
            e['evidence']='primary patch text read and two official before/after stills viewed; original adaptation proposed'
            t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-two-comparison-stills-with-original-proposed-experiment')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id'] in (55,56,57,61):
        e['evidence']='primary production text read and directly inspected official static image evidence; original experiment proposed; no motion or runtime test'
        e['still_images_viewed']=2 if e['id']==57 else 1
        t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-official-static-image-review-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==26:
        e['community_source_read']=True
        e['community_evidence_status']='unverified report; reported game and telemetry not inspected; causation uncorroborated'
        e['evidence']='official platform guidance read, one official example still viewed, and one unverified community report read; original diagnostic exercise proposed'
        t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: platform-text-and-example-still-plus-unverified-community-report')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==42:
        e['evidence']='all primary slide text read and two rendered presentation pages inspected; no audio or playback reviewed'
        t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-two-rendered-slide-stills-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==46:
        e['community_source_read']=True
        e['community_evidence_status']='unverified clipping report; historical scrolling feature corroborated by staff release record, but no report-specific client, image, version or fix inspected'
        e['evidence']='official feature text and unverified community report read; original combined-settings review proposed'
        t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: official-text-and-unverified-community-report-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==49:
        e['community_source_read']=True
        e['community_evidence_status']='Selected report in the same AMA as the presented staff testimony; not independently reproduced or prevalence-verified'
        e['evidence']='selected presented-staff AMA testimony and separate unverified participant report read; original co-op exercise proposed'
        t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: presented-staff-testimony-plus-unverified-community-report')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==34:
        e['sampled_frames_viewed']=1
        e['continuous_footage_viewed']=False
        e['evidence']='primary article text read and only frame 0 of a 98-frame official embedded GIF viewed; original adaptation proposed'
        t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: primary-text-and-one-sampled-frame-with-original-proposed-experiment')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    p.write_text(t,encoding='utf-8')

def front(title,tags='studio-mastery, player-experience, production-study'):
    return f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [{tags}]\n---\n# {title}\n\n'

intro='''This track contains sixty-two original applied studies across seven active research sessions. The sources are primary studio/developer accounts and official guidance, read as text, plus twenty-three directly inspected official still images and one sampled frame from an officially embedded GIF. Three community reports are explicitly unverified and used only to frame investigation questions. Each study separates a narrow source anchor from proposed SMASH or genre exercises, failure diagnoses, acceptance questions and a compact Claude prompt. These notes are research and review guidance; they do not train model weights, certify studio-level capability or demonstrate an implemented game result.

Use one relevant study with the current project rules, the actual asset or behavior under review, and a small evidence package. Avoid loading this entire track for every request. Ask Claude to identify the first failed criterion, propose a bounded revision and state what evidence would falsify its diagnosis. More notes are not a substitute for inspecting the delivered work.

## Practical routes

- **A fight feels wrong:** begin with studies 1–3, then inspect route context in 13 and audiovisual concurrency in 9–10.
- **A new player cannot learn:** begin with 7, then distinguish cue comprehension from execution with 2 and 11.
- **The genre feels generic:** use 4 for horror, 5 for realism, 6 for trend/social play, and 14 for cooperative replay variation. Study 1 includes FPS hit-feedback precedent; 13 examines FPS sightlines without assuming they define an arena fighter.
- **Players have little reason to return:** use 8 and 14, then test whether 6 contains a worthwhile repeated decision.
- **Claude keeps polishing the wrong thing:** use 12 with the actual reference and candidate. Study 9 governs UI hierarchy; study 5 governs selective visual fidelity.
- **Sound feels atmospheric but misleading:** use 15 for spatial identity, 16 for readiness cues and 22 for asset behavior and listening review.
- **Genre controls need explanation:** use 17 for cooperative responsibilities, 18 for assistance boundaries and 19 for rhythm timing contracts.
- **Growth overwhelms the production process:** use 20 for release obligations and 21 for localized interface behavior.
- **Players stall or leave:** use 23 for challenge dimensions, 26 for cohort/funnel interpretation and 30 for the next useful decision after a setback.
- **A system needs a stronger contract:** use 24 for social rights, 25 for progression consequences, 27 for input burden and 28 for external testing.
- **Claude rereads everything or revises the wrong part:** use 29 to route by the missing evidence and compare efficiency with actual acceptance.
- **An environment looks finished but plays differently:** use 31 for art replacement, 32 for changing routes and 36 for contestable control positions.
- **World composition creates the wrong expectation:** use 33 for landmark promises, 34 for horror planning and 35 for social-hub adjacency.
- **Cover looks convincing but plays poorly:** use 38 to review the entire exposure sequence and separate visible shape from tested protection.
- **Management feedback loses context:** use 39 for reversible actions and 40 for incident meaning.
- **Feedback looks twitchy or sounds doubled:** use 41 to distinguish event and ownership causes before altering animation.
- **A quieter genre needs precise polish:** use 42 for thinking-time music, 44 for tactical forecasts and 45 for tactile Foley.
- **Readable information disappears under settings:** use 43 for meaning and 46 for combined-state review.
- **A genre update changes the decision problem:** use 47 for perspective assistance, 48 for threat combinations, 49 for shared resources and 50 for reproducible variants.
- **Mastery and production do not converge:** use 51 for accessible practice loops, 52 for completion obligations, 53 for changed player inferences and 54 for session closure.
- **Map pressure or exploration is unclear:** use 55 for regrouping, 56 for regional identity, 57 for angle-check sequences, 58 for ability/environment compatibility, 59 for action clues and 62 for revisable plans.
- **Spatial testing looks complete too early:** use 60 for opportunity/state coverage and 61 for bounded exploratory charters.
- **Claude needs a fair capability check:** use 37 with the session 004 environment lab; distinguish a verified fixture from a measured game or model result.

## Current project constraints

This batch carries the 2026-10-25 preference snapshot: BZ1 Movement Pack322 locomotion with existing flying characters preserved; Theme089/Inked Steel; protected ability-card text sizes; no generic thin-outline rounded cards or corner glints. Voice-line subtitles remain plain white text without a background. The latest post-M1-combo recovery is 1.1 seconds, with current scoped stun and grab exceptions preserved rather than flattened into an old global rule.

Spider-Man X requires the approved high jump and spin into a super haymaker, not a low lunge. Batman glide remains hold Space, release to end, with no grapple-release flip. R6 remains a rigid-limb block rig, female heroes retain the approved body, and hair must come from high-quality catalog/UGC choices rather than modeled hair. These are constraints for future work; no game or asset was edited here. Consult [current owner preferences](../../../Rules/Owner%20preferences.md) before implementation because this snapshot can become stale.

## Studies

'''
index=front('Player Experience and Production — Studio Mastery Campaign')+intro
for e in entries:
    index+=f"- [{e['id']:02d} — {e['title']}]({quote(e['file'])}): {summaries[e['id']]}\n"
index+='''
## Evidence and next work

Sixty-three primary source entries have relevant body text or presentation sections read. Session 007 adds six primary entries covering five studio/developer articles plus a Guerrilla presentation account and its linked deck. Five meaningful official static images were inspected this session, bringing the track to twenty-three stills plus one GIF frame. Three community reports remain unverified. Seven failed candidates remain discovery-only. No continuous footage, audio, live player session or runtime implementation was reviewed. The large Guerrilla presentation container included unreviewed video; it was discarded after retaining small evidence extracts and a download receipt. Eight proposed review tasks are unattempted. Four new local synthetic coverage checks passed, but they test invented data interpretation rather than Roblox, players or Claude.

Related: [Source ledger](SOURCES.md), [Future gap queue](GAPS.md), [Earlier professional practice library](../../Professional%20Knowledge%20Library%202026-10-24/Studio%20Practice%20and%20Community%20Evidence/INDEX.md), [Earlier player production studies](../../Studio%20Practice%20Expansion%202026-10-24/Player%20Experience%20and%20Production/INDEX.md)
'''
index=index.replace('## Evidence and next work','Use the [review packet](REVIEW_PACKET.md) to turn a study into a bounded evidence request and revision. The eight [session 002 review cards](SESSION002_REVIEW_CARDS.md) provide hypothetical reasoning fixtures; none has been executed or scored. The [session 003 diagnostic lab](SESSION003_DIAGNOSTIC_LAB.md) adds five interpretation exercises, with three local arithmetic checks. The [session 004 environment lab](SESSION004_ENVIRONMENT_LAB.md) adds six evidence-sensitive review tasks and three executed synthetic reachability checks. The [session 005 feedback lab](SESSION005_FEEDBACK_LAB.md) adds six proposed tasks and four executed synthetic event-ledger cases. The [session 006 genre and completion lab](SESSION006_GENRE_LAB.md) adds eight proposed evidence-sensitive review tasks; none was run against Claude or players. The [session 007 environment evidence lab](SESSION007_ENVIRONMENT_EVIDENCE_LAB.md) adds eight proposed review tasks and four executed local synthetic coverage checks. No player or model evaluation ran.\n\n## Evidence and next work')
(D/'INDEX.md').write_text(index,encoding='utf-8')

ledger=[]
source_md=front('Source ledger — Player Experience and Production','studio-mastery, sources, research-evidence')
source_md+='Evidence is source-specific. “Read” means the described article body or focused slide text was accessed and considered, not that embedded media was watched. Publication dates describe historical precedents, not current product availability or performance. Short source anchors are kept narrow; the majority of each study is original proposed analysis and procedure. No direct quotations are used.\n\n'
for sid,title,pub,url,scope,mode in sources:
    used=[e['id'] for e in entries if sid in e['source_ids']]
    row=dict(id=sid,title=title,published=pub,url=url,accessed_date='2026-10-25',status=mode,scope=scope,studies=used,source_kind='community-anecdote' if sid.startswith('C') else 'primary',still_images_viewed=2 if sid in ('S36','S38','S41','S58','S59') else 1 if sid in ('S11','S14','S21','S22','S25','S32','S33','S39','S40','S42','S49','S55','S61') else 0,sampled_frames_viewed=1 if sid=='S34' else 0,continuous_footage_viewed=False,footage_viewed=False,audio_reviewed=False,implementation_tested=False,prior_vault_reused_source=sid=='S33')
    ledger.append(row)
    source_label='Community anecdote' if sid.startswith('C') else 'Primary source'
    source_md+=f'## {sid} — {title}\n\n[{source_label}]({url}) · Published {pub}.\n\n{scope}\n\nEvidence mode: **{mode}**. Used in studies '+', '.join(f'{i:02d}' for i in used)+'.\n\n'
source_md+='## Discovery-only records\n\n'
for b in blocked:
    source_md+=f"- **{b['id']} — [{b['title']}]({b['url']})**: {b['failure']}\n"
source_md+='\nRelated: [Track index](INDEX.md), [Future gap queue](GAPS.md)\n'
(D/'SOURCES.md').write_text(source_md,encoding='utf-8')
(D/'source-ledger.json').write_text(json.dumps(dict(updated_utc=NOW,read_sources=ledger,discovery_only=blocked),indent=2,ensure_ascii=False),encoding='utf-8')

gaps=front('Future gap queue — Player Experience and Production','studio-mastery, research-gaps, validation')+'''
These are proposed next investigations, not claims that the work has already been done. Prioritize evidence that can change an actual production decision over additional generic reading.

| Priority | Gap | Useful evidence | Completion condition |
|---|---|---|---|
| 1 | Actual R6 fight comprehension | Native playback from attacker, defender and observer views with event traces | Compare contact, confirmation and attribution; timestamp only frames actually inspected |
| 1 | Animation/reference acceptance | The owner's reference and current candidate at comparable viewpoints and speeds | Locate the first fidelity or continuity failure; preserve accepted features during one bounded revision |
| 1 | Current UI evidence | Actual Theme089 screen states in quiet and active gameplay | Test decision hierarchy without generic rounded-outline redesign or protected-size changes |
| 1 | Audio quality and overlap | Real listening sessions with repeatable concurrent event timelines | Identify recognition, direction and masking failures; document output device and actual playback |
| 2 | New-player transfer | Consent-based unassisted learning sessions with appropriate participant context | Distinguish teaching success, transfer, execution and comprehension; report sample limits |
| 2 | Arena matchup context | Same route scenarios under ground, ranged and approved flying profiles | Identify route costs and return traps without changing movement to conceal a map defect |
| 2 | Ethical return value | Voluntary returning-player interviews plus appropriate behavior evidence | Separate mastery, expression or discovery value from pressure, confusion and obligation |
| 2 | Access needs | Relevant player evaluation and real settings flows | Verify meaningful alternatives and competitive information parity without universal claims |
| 2 | Replay variation | Recorded scenario versions, event traces and adverse cases | Show distinct understandable decisions; do not use randomness or a proxy score as proof of fun |
| 3 | Blocked Overwatch source | Official article body or another primary developer account | Replace discovery-only status only after real body access; do not infer from snippets |
| 3 | Control art interview | Successful body fetch or a primary alternative | Verify exact article identity and read relevant sections before using as evidence |
| 3 | Genre-specific performance | Representative measured scenes and devices, coordinated with engineering track | Connect optimization changes to preserved player information and tested workload |
| 2 | Weapon readiness and rhythm timing | Delivered event traces and actually reviewed action playback | Separate input acceptance, presentation and judgment; quantify only validated clocks |
| 2 | Co-op and assistance comprehension | Paired learning sessions and evaluated control-setting combinations | Observe both participants and cause-and-effect understanding, not completion alone |
| 2 | Localization states | Appropriate language review plus actual Theme089 state captures | Verify meaning, width, fallback and language switching without unauthorized typography changes |
| 2 | Difficulty and social transitions | Actual challenge variants plus arrival/decline/departure scenarios | Separate comprehension, execution and social-rights failures before revising rules |
| 2 | Progression consequences | Small reward-choice review with player-state and maintenance ledger | Distinguish expression, access and power without assumed earning-rate targets |
| 2 | Input sequences and external testing | Real supported-device sequences and a bounded candidate test | Evaluate burden and release questions with participant and build limits recorded |
| 2 | Efficient evidence routing | Comparable bounded task runs with actual usage and acceptance evidence | Demonstrate reduced irrelevant retrieval without skipping required review |
| 2 | Audio behavioral handoff | Real sound-family assets, playback and cancellation scenarios | Verify endpoints, variation meaning and concurrency; retain rejection history |
| 2 | Art replacement and moving routes | Matched blockout/art views and delivered transitions | Verify movement, visibility, camera and occupancy separately without changing approved locomotion |
| 2 | Landmark and hub comprehension | Arrival/return visits with actual route and access evidence | Separate visual attraction from reachable destinations, service migration and voluntary social time |
| 2 | Cover exposure sequence | Matched before/after views plus current collision, attack and camera evidence | Trace arrival, observation, commitment, repositioning and withdrawal; separate intended benefit from measured player outcomes |
| 2 | Reversal and incident semantics | Actual before/after/reversed states and concurrent issue updates | Verify scope, acknowledgement and resolution without assuming screenshots prove behavior |
| 2 | Puzzle and tactile audio | Actual listened cue families in repeated interactions and thinking pauses | Separate acknowledgement, progress, completion and material identity; log listening context |
| 2 | Combined settings and tactical forecasts | Delivered interaction sequences and explicit information contracts | Check restoration, focus, current assumptions and truthful preview updates |
| 2 | Genre constraints and session closure | Actual multi-view contacts, overlapping threat timelines, shared-resource sessions, saved configurations and voluntary departure flows | Distinguish presentation, fairness, coordination, persistence and chosen stopping points without inferring success from engagement length |
| 2 | Spatial coverage and clue dependencies | Versioned location/state/opportunity records, real player views, and route-change information dependencies | Distinguish missing exposure from absence of defects; test the next inference or commitment rather than path density |
| 2 | Environment review capability | Versioned evidence packets and actual Claude trials | Verify outcomes, calibrate grading and measure usage only against equivalent acceptance obligations |

Three community reports supplied concrete drop-off, enlarged-UI clipping and shared-resource disagreement scenarios with suggestions, without independently verified telemetry, client state, fixes or causal evidence. Further investigation should preserve that distinction and avoid presenting comments as technical authority. TikTok and YouTube discovery alone do not establish that a clip was watched.

No new tool, account or plugin is required by these notes. Existing tool availability and actual runtime capability belong to the campaign's engineering evidence; these studies do not assume every documented integration is installed or authorized. The project owner has not authorized this track to alter the live game.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md)
'''
(D/'GAPS.md').write_text(gaps,encoding='utf-8')

packet=front('Review packet — Evidence before acceptance','studio-mastery, review-template, production')+'''
This is an original reusable production form, not an additional source study or a completed test. It helps Claude retrieve the smallest relevant knowledge, inspect the actual work and explain a bounded decision. Empty fields remain unknown; they are not permission to invent results.

## 1. State the job and preserve accepted work

- **Artifact and revision:** exact local file, asset revision or source revision being reviewed.
- **Player-facing purpose:** what the player should understand, feel or be able to do.
- **Relevant current rules:** links and specific constraints, with dates where the rule changed.
- **Accepted features to preserve:** silhouette, approved movement, UI sizes, material treatment, camera beat or behavior.
- **One primary review question:** an observable problem rather than “is it AAA?”
- **Relevant study:** usually one or two notes from this track, not the whole library.

Scope the question so a failure can guide a revision. “Does the jump preserve the reference's rise, spin and strike structure?” can be inspected. “Make the animation perfect” contains no stopping condition and invites unrelated changes.

## 2. List evidence with its limits

| Evidence | Revision or source | Actual inspection | What it can support | What it cannot support |
|---|---|---|---|---|
| Reference image | Fill in exact source | Still viewed, or not yet viewed | Visible pose, silhouette, material or composition | Continuous movement, timing or sound |
| Reference clip | Fill in URL/local path | Discovery, sampled frames or continuous playback; specify actual scope | Only the observations supported by that scope | Unwatched transitions, unlistened audio or hidden implementation |
| Candidate authoring file | Fill in file/revision | Name the actual views and playback reviewed | Authoring-state findings | Successful delivery or runtime integration by itself |
| Delivered candidate | Fill in build/asset revision | Name actual application and scenarios | Behavior in those scenarios | Untested devices, matchups or long sessions |
| Player evidence | Fill in session context | Observed actions, questions and coaching | Bounded comprehension or usability findings | Population-wide prevalence from a convenience sample |

Do not write “tested” in place of the actual test. A document read, function discovered, export produced and gameplay run are different events. If the relevant evidence is missing, identify the smallest capture or experiment needed next.

## 3. Compare competing explanations

For each complaint, list at least two plausible causes when the evidence permits. Attach a discriminating observation to each. A defender who cannot respond may have missed the cue, lacked an available response, been under another effect or encountered a logic defect. Repeating the same confident diagnosis in stronger language does not resolve the alternatives.

Use this compact row: **symptom → competing cause → evidence needed → actual observation → confidence and remaining gap**. Confidence should follow the evidence. It is acceptable for a row to end with “not yet distinguishable.”

## 4. Make independent gate decisions

| Gate | Pass evidence | Typical failure | Decision |
|---|---|---|---|
| Reference fidelity | Comparable inspected source and candidate | Wrong action structure or silhouette | Pass, fail or not evaluated |
| Motion continuity | Actual playback through relevant entries and exits | Twitch, slide, unexplained reversal or missing settle | Pass, fail or not evaluated |
| Player readability | Contextual comprehension evidence | Correct result that appears misleading | Pass, fail or not evaluated |
| Behavior | Actual current-contract checks | Wrong target, duration, cleanup or control state | Pass, fail or not evaluated |
| Delivery and cost | Delivered artifact and representative measurement | Import success mistaken for integration; unmeasured workload | Pass, fail or not evaluated |

These gates are not averaged. A failed behavior gate is not cancelled by excellent materials. An early pose pass can legitimately leave motion untested if the next required stage is clear.

## 5. Write one bounded revision

Describe the smallest change supported by the first important failure. Name what must remain unchanged, the expected visible or behavioral difference, and the comparison that will determine whether it helped. Record the revised artifact identifier. If the change creates a regression, reopen the relevant gate rather than silently broadening the task.

Hypothetical example: a candidate is described as a low lunge while the approved Spider-Man brief requires a high jump and spin. If comparable playback confirms that mismatch, revise the action structure before increasing effect density. If no playback was inspected, the correct status is an unresolved report, not a fabricated frame analysis. The actual game's current timing and scoped exception still apply.

## 6. Report efficiently

Return the main finding, evidence scope, first failed gate, bounded revision and next acceptance check. Include unresolved limits once, clearly. Link the relevant study and artifact instead of pasting the entire vault into the response. This reduces repeated context while retaining the information necessary for a reviewer to disagree or reproduce the check.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Future gap queue](GAPS.md), [Acceptance study](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md)
'''
(D/'REVIEW_PACKET.md').write_text(packet,encoding='utf-8')

def words(t):
    t=re.sub(r'^---\n.*?\n---\n','',t,flags=re.S)
    t=re.sub(r'\[([^\]]+)\]\([^\)]+\)',r'\1',t)
    t=re.sub(r'^Related:.*$','',t,flags=re.M)
    return len(re.findall(r"\b[\w]+(?:[’'\-][\w]+)*\b",t))
errors=[];link_count=0
for p in sorted(D.glob('*.md')):
    t=p.read_text(encoding='utf-8')
    for k in ('title:','date:','tags:','Related:'):
        if k not in t: errors.append(f'{p.name}: missing {k}')
    for label,target in re.findall(r'\[([^\]]+)\]\(([^\)]+)\)',t):
        if re.match(r'^[a-z]+:',target): continue
        target=target.split('#')[0]
        if not target: continue
        link_count+=1
        if not (p.parent/unquote(target)).resolve().exists():errors.append(f'{p.name}: broken {target}')
    if p.name!='INDEX.md' and quote(p.name) not in index:errors.append(f'{p.name}: not indexed')
for e in entries:
    p=D/e['file'];t=p.read_text(encoding='utf-8')
    e.update(words=words(t),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),summary=summaries[e['id']])
    if e['words']<500:errors.append(f'{p.name}: unexpectedly short {e["words"]}')
    for sid in e['source_ids']:
        if sid not in {s[0] for s in sources}: errors.append(f'{p.name}: unknown source {sid}')
manifest=dict(schema_version=1,title='Studio Mastery Campaign Player Experience and Production',date='2026-10-25',session_start_utc=START,session_end_utc=NOW,updated_utc=NOW,session_elapsed_minutes=round((datetime.fromisoformat(NOW)-datetime.fromisoformat(START)).total_seconds()/60,2),elapsed_time_note='Child active session wall interval; parent owns campaign accounting and must not add parallel helper time twice.',study_count=len(entries),study_words=sum(e['words'] for e in entries),markdown_count=len(list(D.glob('*.md'))),source_bodies_or_focused_presentations_read=len(sources),discovery_only_sources=len(blocked),media_viewed=0,audio_reviewed=0,runtime_implementations_tested=0,studies=entries,support_files=[dict(file=p.name,words=words(p.read_text(encoding='utf-8')),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(D.glob('*.md')) if p.name in ('INDEX.md','SOURCES.md','GAPS.md','REVIEW_PACKET.md','SESSION002_REVIEW_CARDS.md','SESSION003_DIAGNOSTIC_LAB.md','SESSION004_ENVIRONMENT_LAB.md','SESSION005_FEEDBACK_LAB.md','SESSION006_GENRE_LAB.md','SESSION007_ENVIRONMENT_EVIDENCE_LAB.md')])
media=D/'Records/References/Bungie-Eventide-Labs-callout-map.jpg'
manifest['source_bodies_or_focused_presentations_read']=len([s for s in sources if s[0].startswith('S')])
manifest['community_sources_read']=len([s for s in sources if s[0].startswith('C')])
manifest['still_images_viewed']=23
manifest['sampled_frames_viewed']=1
manifest['continuous_footage_viewed']=0
manifest['media_viewed']=24
manifest['reference_media']=[dict(file=media.relative_to(D).as_posix(),source_url='https://images.contentstack.io/v3/assets/blte410e3b15535c144/bltf7c9e6a1d9e9d4cc/663295995b8ef3af2125c074/COM_BNG_EVENTIDE_LABS_4K.jpg',source_id='S11',kind='official map callout diagram',inspection='one still viewed, original 3840x2160 displayed resized to 2048x1152',bytes=media.stat().st_size,sha256=hashlib.sha256(media.read_bytes()).hexdigest())]
for name,sid,url,kind,inspection in [
('../../Studio Practice Expansion 2026-10-24/Second Pass/Art and World Production/Sources/VALORANT_Muzzle_Concepts.jpg','S14','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/ada2a310713ce6a63194824e44ec43b30f19d75e-1920x1080.jpg','official weapon VFX concept sheet','existing vault image inspected again at 1920x1080; byte-identical temporary copy removed; no timing or audio analysis'),
('Bungie-Tenacious-Design-2016.pdf','S21','https://media.gdcvault.com/gdc2016/Presentations/Candland_David_Tenacious_Design_and.pdf','primary presentation PDF','downloaded 80-page deck; focused extracted text pages 41–51 plus introduction pages 1–3 and section heading page 40; page 45 rendered and inspected'),
('Bungie-UI-Localization-45.png','S21','https://media.gdcvault.com/gdc2016/Presentations/Candland_David_Tenacious_Design_and.pdf','local rendering of primary PDF page 45','one still viewed at 1600x900; no runtime interface or talk reviewed'),
('Nintendo-Wonder-Difficulty-Selection.jpg','S22','https://assets.nintendo.com/image/upload/q_auto/f_auto/c_fill%2Cw_813/dpr_2.0/ncom/en_US/articles/2023/ask-the-developer-vol-11-smbw/Popup/Switch_SMBW_AskTheDevs_Popup13','official course-selection screenshot','one still viewed at 1626x915; no interactive navigation or gameplay tested'),
('Roblox-Retention-Cohort-Example.png','S25','https://prod.docsiteassets.roblox.com/assets/analytics/retention/CohortAnalysis.png','official retention cohort documentation example','one still viewed at 1600x596; documentation sample, not SMASH analytics'),
]:
    p=D/name if name.startswith('../') else D/'Records/References'/name
    added_session='session003' if sid in ('S22','S25') else 'session002' if sid=='S21' else None
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='reused-existing-vault-file' if name.startswith('../') else 'retained-local-reference',added_session=added_session))
for name,sid,url,kind,inspection in [
('Lotus-Door-Concept.jpg','S32','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/46ad59fa46fa4a48ebcf20462bc75fb9816b6ff3-1555x875.jpg','official concept illustration','viewed at 1555x875; one still only'),
('Tsushima-Environment-Featured.jpg','S33','https://blog.playstation.com/tachyon/2020/07/200709-GoT-Env-Featured.jpg?crop_strategy=smart&resize=1088%2C612','official featured environment still','viewed at 1088x612; no navigation or motion evidence'),
('Amnesia-Administration-Reference.gif','S34','https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExMzI2YTc4ZjcxMDFiZGRiOWQ5NzU1Y2Y1OTk1MjljY2ZiNWIxNGQ4YSZlcD12MV9pbnRlcm5hbF9naWZzX2dpZklkJmN0PWc/EnNpeeEVJrtan9ncF8/giphy.gif','officially embedded GIF reference container','98-frame container downloaded; only frame 0 extracted and inspected, no continuous playback'),
('Amnesia-Administration-Frame000.png','S34','https://blog.playstation.com/2023/06/01/amnesia-the-bunker-launches-june-6/','local extraction from official embedded GIF','only frame 0 inspected at 480x270; not an extra independent source'),
('Split-Layout-Early.jpg','S36','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/469a6e9c39a032cef7d0a1700f0686a6daae76f2-1190x944.jpg','official historical map diagram','viewed at 1190x944; official gallery title Split Version 2 verified in page HTML'),
('Split-Layout-Later.jpg','S36','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/84d609fc02fb5bde70848b07dfae1858e4d4b93e-971x971.jpg','official historical map diagram','viewed at 971x971; official gallery title Split Version 4 verified in page HTML'),
('Pearl-B-Screen-Before.jpg','S38','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/e9bdd88399f8cd675162434c77b5c10ddd83870a-1920x1080.jpg','official historical before screenshot','viewed at 1920x1080; before label verified in official page HTML; no runtime tested'),
('Pearl-B-Screen-After.jpg','S38','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/3f3ac551eb66a43a56ac136547abada07b90b5a9-1920x1080.jpg','official historical after screenshot','viewed at 1920x1080; after label verified in official page HTML; no runtime tested'),
]:
    p=R/'References'/name
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session='session004'))
for name,sid,url,kind,inspection in [
('Factorio-Undo-Tooltip.png','S39','https://cdn.factorio.com/assets/blog-sync/fff-412-undo-tooltip.png','official UI still','directly inspected; no interaction or motion reviewed'),
('Factorio-Alert-Overview.png','S40','https://cdn.factorio.com/assets/blog-sync/fff-400-alerts-gui.png','official UI still','directly inspected; no interaction or motion reviewed'),
('Pentiment-Easy-Fonts.jpg','S42','https://media.obsidian.net/images/pentiment/v1/menus/easy-fonts.jpg','official settings still','directly inspected; no configuration operated or narration heard'),
('Cocoon-Game-Audio-Playthrough.pdf','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','primary presenter PDF','24-page text extracted and read; only pages 12 and 22 visually inspected as local renders; no audio or demo playback'),
('Cocoon-Slide-12.png','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','local PDF page rendering','page 12 viewed at 1080x608; authoring graph and instrument interface, no audio judged'),
('Cocoon-Slide-22.png','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','local PDF page rendering','page 22 viewed at 1080x608; paired gameplay stills only, no temporal or audio inference'),
]:
    p=R/'References'/name
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session='session005'))
for item in json.loads((R/'session006-reference-discovery.json').read_text(encoding='utf-8'))['items']:
    p=R/'References'/item['file']
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=item['source_id'],source_url=item['url'],kind='officially published historical gameplay or settings still',inspection='one still directly viewed; no operation, motion or audio reviewed',bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session='session006'))
for name,sid,url,kind,inspection in json.loads((R/'session007-reference-records.json').read_text(encoding='utf-8')):
    p=R/'References'/name
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session=SESSION_ID))
previous=[json.loads((R/f'{sid}-audit.json').read_text(encoding='utf-8')) for sid in ('session001','session002','session003','session004','session005','session006')]
session=dict(session_id=SESSION_ID,session_start_utc=START,session_end_utc=NOW,session_elapsed_minutes=manifest['session_elapsed_minutes'],added_study_ids=[e['id'] for e in entries if e['id']>=55],added_study_words=sum(e['words'] for e in entries if e['id']>=55),new_to_track_primary_source_ids=[f'S{i:02d}' for i in range(58,64)],new_primary_source_ids=[f'S{i:02d}' for i in range(58,64)],reread_prior_vault_source_ids=[],source_novelty_limit='Six new entries to this track; no exhaustive global novelty claim. Guerrilla landing page and linked deck form one evidence entry.',new_community_source_ids=[],new_distinct_article_pages_read=6,new_presentations_text_read=1,new_still_images_viewed=5,new_sampled_frames_viewed=0,new_primary_presentations_downloaded=1,new_primary_presentation_containers_retained=0,claude_evaluation_runs=0,new_reference_bytes_retained=sum(x['bytes'] for x in manifest['reference_media'] if x.get('added_session')==SESSION_ID),footage_viewed=0,continuous_footage_viewed=0,audio_reviewed=0,runtime_tested=0,validation_errors=errors,concrete_outputs=['Eight studies 55–62 on multi-front pressure, regional identity, angle sequencing, ability/environment contracts, action clues, spatial coverage, exploratory QA and plan revision','Six new primary source entries; full relevant article bodies or focused presentation text and notes read','Five meaningful official static images inspected, no motion or audio','Eight proposed review tasks and four executed local synthetic spatial-interpretation checks','Own routing, sources, gaps, hashes and local-link checks refreshed'],time_accounting='Actual child start observed at12:31:21UTC; root start12:29:29 not counted as child work. Parent must not add concurrent helper time.')
(R/f'{SESSION_ID}-audit.json').write_text(json.dumps(session,indent=2,ensure_ascii=False),encoding='utf-8')
manifest['session_id']=SESSION_ID
manifest['sessions']=previous+[session]
manifest['child_active_minutes_across_sessions']=round(sum(s['session_elapsed_minutes'] for s in manifest['sessions']),2)
manifest['media_count_definition']='media_viewed counts twenty-three still images (including three rendered PDF pages and one extracted presentation image) plus one sampled GIF frame. The PDF and GIF containers are not extra visual reviews. continuous_footage_viewed remains zero.'
(R/'media-validation.json').write_text(json.dumps(dict(updated_utc=NOW,files=manifest['reference_media'],all_present=all((D/m['file']).exists() for m in manifest['reference_media']),notes='PDF metadata verified as 80 pages for Bungie and 24 pages for COCOON. Still image dimensions and view scopes are recorded separately. No continuous footage or audio reviewed.'),indent=2,ensure_ascii=False),encoding='utf-8')
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
validation=dict(updated_utc=NOW,study_count=len(entries),study_words=manifest['study_words'],min_study_words=min(e['words'] for e in entries),max_study_words=max(e['words'] for e in entries),markdown_count=manifest['markdown_count'],local_links_checked=link_count,errors=errors,pass_all=not errors,checks=['title/date/tags/Related metadata','all local markdown targets exist','all studies and support notes linked from INDEX','source IDs resolve','per-study SHA256 refreshed','study body word count excludes YAML and Related navigation'])
(D/'validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(validation,indent=2))
print(json.dumps([{e['id']:e['words']} for e in entries]))
