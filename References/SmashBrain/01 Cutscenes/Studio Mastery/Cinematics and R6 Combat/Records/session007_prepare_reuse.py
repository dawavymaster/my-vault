from pathlib import Path
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session007_samples.py').read_text(encoding='utf-8');a=s.index('jobs=');b=s.index("p=R/",a)
s=s[:a]+"jobs=[('6McCtGP5wiY','ensemble',[7.3,9.3,11.3,13.3,15.3,17.3,19.3,21.3,23.3,25.3,27.3,29.3]),('6McCtGP5wiY','different-attitudes',[31.3,33.3,35.3,37.3,39.3,41.3,43.3,45.3,47.3,49.3,51.3,53.3]),('6McCtGP5wiY','aftermath',[71.3,73.3,75.3,77.3,79.3,81.3,83.3,85.3,87.3,89.3,91.3,93.3])]\n"+s[b:]
s=s.replace("M/f'{vid}-video-only.mp4'", "Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/Media/6McCtGP5wiY.mp4')")
(R/'session007_reuse_samples.py').write_text(s,encoding='utf-8')
