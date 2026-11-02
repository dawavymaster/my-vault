---
title: Rewarded video genre guides — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/rewarded-video-guides.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/rewarded-video-guides.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rewarded video genre guides

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/rewarded-video-guides.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Learn how to increase earnings with rewarded video and get inspiration from top games in your genre.

  <style>{`
    .guide-grid {
      width: 100%;
    }
    .guide-card {
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid var(--color-stroke-default);
      background: var(--color-surface-200);
      height: 100%;
      width: 100%;
      display: flex;
      flex-direction: column;
    }
    .guide-card img {
      width: 100%;
      aspect-ratio: 16/9;
      object-fit: cover;
      display: block;
    }
    .guide-card-body {
      padding: 12px 16px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-top: auto;
    }
    .guide-card-text {
      min-width: 0;
    }
    .guide-pdf-btn {
      background-color: var(--color-system-emphasis) !important;
      color: var(--color-extended-white-100) !important;
      padding: 14px 20px !important;
      min-height: 42px;
    }
  `}</style>

{(() => {
const GuideCard = ({ title, src, alt, pdfHref }) => (



<div className="guide-card-body">
<div className="guide-card-text">


{title}




2026 Guide


</div>
<Button href={pdfHref} variant="contained" size="small" className="guide-pdf-btn">
Open PDF
</Button>
</div>


);

const guides = [
{
title: 'Incremental Sim',
src: '/assets/ads/sim.png',
alt: 'Neon bar chart representing incremental simulator genre games.',
pdfHref: '/assets/ads/IncrementalSim_Playbook.pdf',
},
{
title: 'Obbies',
src: '/assets/ads/obby.png',
alt: 'Obby platforms over water in a 3D puzzle platformer scene.',
pdfHref: '/assets/ads/Obby_Playbook.pdf',
},
{
title: 'RPG Playbook',
src: '/assets/ads/rpg.png',
alt: 'Colorful RPG town with blocky characters and houses.',
pdfHref: '/assets/ads/RPG_Playbook.pdf',
},
{
title: 'Tycoon',
src: '/assets/ads/tycoon.png',
alt: 'Tycoon amusement park with rides and buildings.',
pdfHref: '/assets/ads/Tycoon_Playbook.pdf',
},
{
title: 'Sports',
src: '/assets/ads/sports.png',
alt: 'Characters watching a football game in a sports genre experience.',
pdfHref: '/assets/ads/Sports_Playbook.pdf',
},
{
title: 'Survival',
src: '/assets/ads/survival.png',
alt: 'Survival genre experience thumbnail.',
pdfHref: '/assets/ads/Survival_Playbook.pdf',
},
];

return (<>


{guides.map((guide, i) => (


<GuideCard {...guide} />


))}


</>);
})()}

Related: [Subject index](../../Indexes/production.md) · [Reference home](../../INDEX.md)
