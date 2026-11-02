---
title: +1 Speed Keyboard Escape — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/ad-placements/1speed.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/ad-placements/1speed.md
license: CC-BY-4.0 prose; MIT code samples
---

# +1 Speed Keyboard Escape

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/ad-placements/1speed.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

<style>{`
    main h1 { display: none !important; }
    .placement-badge {
      display: inline-block;
      background: var(--color-system-emphasis);
      border: none;
      border-radius: 6px;
      padding: 4px 10px;
      font-size: 12px;
      font-weight: 600;
      color: var(--color-extended-white-100);
    }
    .placement-screenshot {
      width: 100%;
      border-radius: 14px;
      border: 1px solid var(--color-stroke-default);
      display: block;
    }
    .detail-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-top: 16px;
    }
    .detail-grid > div:last-child {
      grid-column: 1 / -1;
    }
    .detail-card {
      background: var(--color-surface-200);
      border-radius: 12px;
      padding: 20px 24px;
    }
    .detail-label {
      font-size: 18px;
      font-weight: 700;
      margin-bottom: 6px;
      color: var(--color-content-emphasis);
    }
    .detail-value {
      font-size: 15px;
      color: var(--color-content-muted);
    }
    .back-link {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 14px;
      font-weight: 600;
      color: var(--color-system-emphasis);
      text-decoration: none;
      margin-bottom: 24px;
    }
    .back-link:hover {
      color: var(--color-system-emphasis);
      text-decoration: none;
    }
  `}</style>

  {(() => {
  const heroTitleStyle = {
    fontSize: 48,
    fontWeight: 800,
    letterSpacing: '-0.03em',
    lineHeight: 1.0,
    margin: '6px 0 12px',
  };
  const sectionTitleStyle = {
    fontSize: 20,
    fontWeight: 700,
    marginBottom: 16,
  };
  const placementStyle = { marginBottom: 56 };

  const DetailField = ({ label, value }) => (
    <div className="detail-card">
      <div className="detail-label">{label}</div>
      <div className="detail-value">{value}</div>
    </div>
  );

  const Placement = ({ number, src, alt, location, reward, rewardType, highlights, href }) => (
    <div style={placementStyle}>
      <a href={href} target="_blank" rel="noopener noreferrer" style={{ display: 'block', maxWidth: '60%' }}>
        
      </a>
        <div className="detail-grid">
          <DetailField label="Placement location" value={location} />
          <DetailField label="Reward type" value={reward} />
          <DetailField label="Key highlights" value={highlights} />
        </div>
    </div>
  );

  return (<>
    <div style={{ marginBottom: 48, marginTop: -48 }}>
      <a className="back-link" href="./index.md"><b>← Back to ad placements</b></a>
      <div style={heroTitleStyle}>+1 Speed Keyboard Escape</div>
      <span className="placement-badge">Pop-up</span>
    </div>

    <Placement
      number={1}
      href="https://www.roblox.com/games/95082159892680/FUSE-1-Speed-Keyboard-Escape-Candy-Chocolate"
      src="/assets/ads/1speed.png"
      alt="+1 Speed Keyboard Escape rewarded video placement in a pop-up"
      location="Pop-up"
      reward="Revive"
      highlights={<>Provides a seamless, pop-up second-chance revive directly within the active game loop. This helps players protect their hard-earned progress and reduces friction during difficult sections of the run.</>}
    />
  </>);
  })()}

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
