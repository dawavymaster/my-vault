from pathlib import Path
R=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/Records')
t=(R/'session007_prose_review.py').read_text(encoding='utf-8').replace('session007','session008').replace('>=58','>=66').replace('<58','<66')
(R/'session008_prose_review.py').write_text(t,encoding='utf-8')
print('Prepared prose comparison')
