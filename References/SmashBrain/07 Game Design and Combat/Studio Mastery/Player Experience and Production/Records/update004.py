from pathlib import Path
R=Path(__file__).resolve().parent
p=R/'finalize.py';s=p.read_text(encoding='utf-8')
source="('S38','Riot Games — VALORANT Patch Notes 6.11','2023-06-06','https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-6-11/','Relevant Pearl map-update body read. Official B Site Screen before/after images inspected at 1920x1080; filenames and ordering verified in the official page HTML. No client behavior, collision, penetration or balance measured.','official-patch-record-and-two-stills-reviewed'),\n"
s=s.replace(']\nblocked=[',source+']\nblocked=[',1)
s=s.replace("37:'Design fair Claude tasks that grade delivered outcomes and evidence scope, with honest efficiency comparisons.',","37:'Design fair Claude tasks that grade delivered outcomes and evidence scope, with honest efficiency comparisons.',\n38:'Review cover through arrival, observation, commitment, repositioning and withdrawal rather than one concealment view.',")
s=s.replace('(13,16,21,23,26,32,33,36)', '(13,16,21,23,26,32,33,36,38)')
s=s.replace("2 if e['id']==36 else 1","2 if e['id'] in (36,38) else 1")
s=s.replace("        (R/f\"{e['id']:02d}.json\").write_text", "        if e['id']==38:\n            e['evidence']='primary patch text read and two official before/after stills viewed; original adaptation proposed'\n            t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-two-comparison-stills-with-original-proposed-experiment')\n        (R/f\"{e['id']:02d}.json\").write_text",1)
replacements={
 'thirty-seven original':'thirty-eight original',
 'nine directly inspected':'eleven directly inspected',
 'Thirty-seven primary':'Thirty-eight primary',
 'adds seven source entries':'adds eight source entries',
 'not seven globally new':'not eight globally new',
 'Nine official stills':'Eleven official stills',
 "2 if sid=='S36' else":"2 if sid in ('S36','S38') else",
 "manifest['still_images_viewed']=9":"manifest['still_images_viewed']=11",
 "manifest['media_viewed']=10":"manifest['media_viewed']=12",
 'range(31,38)':'range(31,39)',
 "['S31','S32','S34','S35','S36','S37']":"['S31','S32','S34','S35','S36','S37','S38']",
 'Six anchors absent':'Seven anchors absent',
 'new_still_images_viewed=4':'new_still_images_viewed=6',
 'Seven applied studies 31–37':'Eight applied studies 31–38',
 'control positions and fair Claude evaluation':'control positions, fair Claude evaluation and cover exposure sequences',
 'Seven primary readings':'Eight primary readings',
 'Four official stills plus':'Six official stills plus',
 'counts nine still images':'counts eleven still images',
}
for a,b in replacements.items():s=s.replace(a,b)
s=s.replace('- **Claude needs a fair capability check:**','- **Cover looks convincing but plays poorly:** use 38 to review the entire exposure sequence and separate visible shape from tested protection.\n- **Claude needs a fair capability check:**')
marker="('Split-Layout-Later.jpg','S36','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/84d609fc02fb5bde70848b07dfae1858e4d4b93e-971x971.jpg','official historical map diagram','viewed at 971x971; official gallery title Split Version 4 verified in page HTML'),"
addition="\n('Pearl-B-Screen-Before.jpg','S38','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/e9bdd88399f8cd675162434c77b5c10ddd83870a-1920x1080.jpg','official historical before screenshot','viewed at 1920x1080; before label verified in official page HTML; no runtime tested'),\n('Pearl-B-Screen-After.jpg','S38','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/3f3ac551eb66a43a56ac136547abada07b90b5a9-1920x1080.jpg','official historical after screenshot','viewed at 1920x1080; after label verified in official page HTML; no runtime tested'),"
s=s.replace(marker,marker+addition)
p.write_text(s,encoding='utf-8')
p=R/'quality_audit.py';s=p.read_text(encoding='utf-8')
s=s.replace('(13,16,21,23,26)','(13,16,21,23,26,36)')
s=s.replace("'No footage viewing or audio listening claimed'","'One GIF frame sampled; no continuous footage viewing or audio listening claimed'")
s=s.replace("'Five unique official stills actually inspected: map, weapon concept, localization slide, course-selection screen and cohort example; no timing inferred'","'Eleven official stills inspected across the track, plus one sampled GIF frame; no motion timing inferred'")
s=s.replace("'Three local synthetic arithmetic cases executed; written competence exercises remain unattempted and no Claude evaluation ran'","'Three local synthetic arithmetic cases and three graph cases executed; written competence exercises remain unattempted and no Claude evaluation ran'")
p.write_text(s,encoding='utf-8')
