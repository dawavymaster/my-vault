---
title: Discover ad placements — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/ad-placements/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/ad-placements/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Discover ad placements

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/ad-placements/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

See how other games have implemented rewarded video for inspiration.

  <style>{`
    .placement-card {
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid var(--color-stroke-default);
      background: var(--color-surface-0);
      height: 100%;
      display: flex;
      flex-direction: column;
    }
    .placement-card img {
      width: 100%;
      max-height: 450px;
      aspect-ratio: 16/9;
      object-fit: cover;
      display: block;
    }
    .placement-card-body {
      padding: 12px 16px 16px;
    }
  `}</style>

  {(() => {
  const sectionStyle = { marginBottom: 64 };

  const PlacementCard = ({ title, placement, src, alt, href }) => {
    const card = (
      

        
        <div className="placement-card-body">
          

            {title}
          

          

            {placement}
          

        </div>
      

    );
    if (href) {
      return <a href={href} style={{ textDecoration: 'none', color: 'inherit', display: 'flex', flex: 1 }}>{card}</a>;
    }
    return card;
  };

  const PlacementSection = ({ label, children }) => (
    <div style={sectionStyle}>
      

        {label}
      

      {children}
    </div>
  );

  const placements = {
    inMenu: [
      { title: 'Adopt Me', placement: 'In Menu', src: '/assets/ads/adoptme.webp', href: './adoptme.md' },
    ],
    hud: [
      { title: 'Barry\'s Prison Run', placement: 'HUD', src: '/assets/ads/barrysprisonrun.webp', href: './barrysprisonrun.md' },
      { title: 'Brookhaven', placement: 'HUD', src: '/assets/ads/brookhaven.webp', href: './brookhaven.md' },
      { title: 'Grow a Garden', placement: 'HUD', src: '/assets/ads/growagarden.webp', href: './growagarden.md' },
      { title: 'Sols RNG', placement: 'HUD', src: '/assets/ads/sols.webp', href: './sols.md' },
    ],
    inShop: [
      { title: 'Blue Lock Rivals', placement: 'In Shop', src: '/assets/ads/bluelock.webp', href: './bluelock.md' },
    ],
    popup: [
      { title: 'Evade', placement: 'Pop-up', src: '/assets/ads/evade.webp', href: './evade.md' },
      { title: '+1 Speed Keyboard Escape', placement: 'Pop-up', src: '/assets/ads/1speed.webp', href: './1speed.md' },
    ],
    inWorld: [
      { title: 'RIVALS', placement: 'In World', src: '/assets/ads/rivals.webp', href: './rivals.md' },
    ],
  };

  const renderSection = (label, cards) => (
    <PlacementSection label={label}>
      

        {cards.map((card, i) => (
          

            <PlacementCard {...card} />
          

        ))}
      

    </PlacementSection>
  );

  return (<>
    {renderSection('In menu', placements.inMenu)}
    {renderSection('HUD', placements.hud)}
    {renderSection('In shop', placements.inShop)}
    {renderSection('Pop-up', placements.popup)}
    {renderSection('In world', placements.inWorld)}
  </>);
  })()}

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
