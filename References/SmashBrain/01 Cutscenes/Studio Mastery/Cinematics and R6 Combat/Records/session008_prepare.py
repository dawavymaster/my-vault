from pathlib import Path
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session007_samples.py').read_text(encoding='utf-8');a=s.index('jobs=');b=s.index("p=R/",a)
s=s[:a]+"jobs=[('yP0zYYpE5_o','overview-a',[4,10,16,22,28,34,40,46,52,58,64,70]),('yP0zYYpE5_o','overview-b',[73,76,79,82,85,88,91,94,97,100,103,106]),('-VJMHCs45NE','overview',[2,6,10,14,18,22,26,30,34,38,42,46])]\n"+s[b:];s=s.replace('session007','session008').replace('-s007-','-s008-');(R/'session008_samples.py').write_text(s,encoding='utf-8')
