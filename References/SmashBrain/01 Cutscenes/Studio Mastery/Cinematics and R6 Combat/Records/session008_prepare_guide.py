from pathlib import Path
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session008_samples.py').read_text(encoding='utf-8');a=s.index('jobs=');b=s.index("p=R/",a);s=s[:a]+"jobs=[('c2U3nex-8C4','guide-overview',[15,35,55,75,95,115,135,155,175,195,215,235]),('c2U3nex-8C4','guide-later',[250,265,280,295,310,325,340,355,370,385,400,415])]\n"+s[b:];(R/'session008_guide_samples.py').write_text(s,encoding='utf-8')
