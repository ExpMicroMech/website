#!/usr/bin/env python3
"""Rebuild the word cloud on /publications/ from _data/pubs.yml.
Needs: pip install wordcloud pyyaml, and a serif .ttf saved as ss.ttf in the working folder
(Source Serif 4 Semibold). Run from an empty folder: python3 path/to/make_wordcloud.py
It fetches abstracts, writes wordcloud-wide.webp and wordcloud-narrow.webp; copy both to assets/images/."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
import yaml,json,re,urllib.request,urllib.parse,time
d=yaml.safe_load(open(ROOT/'_data/pubs.yml',encoding='utf-8'))
items=[(s['id'],p) for s in d if s['id'] not in ('software','data') for p in s['items']]
dois=sorted({p['doi'].lower() for _,p in items if p.get('doi')})
ab={}
safe=[x for x in dois if not re.search(r'[|,<>;()]',x)]
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'expmicromech-wordcloud (mailto:ben.britton@ubc.ca)'} ),timeout=40))
def add(w):
    inv=w.get('abstract_inverted_index')
    if inv and w.get('doi'):
        pos=sorted((i,t) for t,v in inv.items() for i in v)
        ab[w['doi'].lower().split('doi.org/')[1]]=' '.join(t for _,t in pos)
def s2():
    for i in range(0,len(dois),400):
        body=json.dumps({'ids':['DOI:'+x for x in dois[i:i+400]]}).encode()
        for t in range(6):
            try:
                r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract,externalIds',data=body,headers={'Content-Type':'application/json'}),timeout=60))
                for x,w in zip(dois[i:i+400],r):
                    if w and w.get('abstract'): ab[x]=w['abstract']
                break
            except Exception as e: print('s2',e); time.sleep(15*(t+1))
s2()
try:
    for i in range(0,len(safe),40):
        for w in get('https://api.openalex.org/works?per-page=100&filter=doi:'+urllib.parse.quote('|'.join(safe[i:i+40]),safe='|/:.'))['results']: add(w)
        time.sleep(2)
except Exception as e: print('openalex',e)
print('after s2+openalex',len(ab),'of',len(dois))
for x in dois:
    if x not in ab:
        try:
            m=get('https://api.crossref.org/works/'+urllib.parse.quote(x))['message']
            if m.get('abstract'): ab[x]=re.sub('<[^>]+>',' ',m['abstract'])
        except Exception: pass
print('items',len(items),'with doi',len(dois),'abstracts',len(ab))
json.dump({'titles':[p['title'] for _,p in items],'abstracts':list(ab.values())},open('corpus.json','w'))

import json,re,html,collections,random
from wordcloud import WordCloud, STOPWORDS
c=json.load(open('corpus.json'))
text=html.unescape(' . '.join(c['titles']+c['abstracts']))
text=re.sub(r'<[^>]+>',' ',text)
text=re.sub(r'\\documentclass.*?\\end\{document\}',' ',text,flags=re.S)
text=re.sub(r'\$[^$]{0,80}\$',' ',text)
# phrases kept whole
ph=[(r'electron back[- ]?scatter(?:ed)? diffraction(?: \(EBSD\))?','EBSD'),(r'high[- ](?:angular )?resolution EBSD|HR[- ]EBSD','HR-EBSD'),(r'digital image correlation(?: \(DIC\))?','DIC'),
    (r'focus(?:s)?ed ion[- ]beam(?: \(FIB\))?','FIB'),(r'scanning electron microscop(?:e|y)(?: \(SEM\))?','SEM'),(r'crystal[- ]plasticity','crystal_plasticity'),
    (r'electron microscopy','electron_microscopy'),(r'strain[- ]rate','strain_rate'),(r'grain[- ]boundar(?:y|ies)','grain_boundary'),(r'electron channelling contrast imaging(?: \(ECCI\))?','ECCI'),
    (r'machine learning','machine_learning'),(r'slip[- ]system(?:s)?','slip_system'),(r'pattern[- ]matching','pattern_matching'),(r'finite[- ]element','finite_element'),(r'Zircaloy','Zircaloy')]
for a,b in ph: text=re.sub(a,b,text,flags=re.I)
tok=re.findall(r'[A-Za-z][A-Za-z_\-]*[A-Za-z0-9]',text)
stop={w.lower() for w in STOPWORDS}|set('''using used use uses study studies studied result results show shows shown showing paper work approach approaches method methods methodology based via new novel different also however here present presented presents
analysis investigate investigated investigation demonstrate demonstrated demonstrates observed observe observation observations within well two three one first can may provide provides provided important understanding understand due effect effects
high low large small number range role key found find findings reveal reveals revealed measure measured measurement measurements measuring technique techniques data model models material materials properties property behaviour behavior
condition conditions process processes performed perform including include includes compared compare comparison significant significantly potential further application applications applied obtained obtain develop developed development enable enables enabled
increase increased increasing decrease decreased higher lower respectively various each between through during after before under over into along across towards toward than such thus therefore while where whereas when which this these those there their they our we its it is are was were be been being has have had the of and in to a an for with by on at as from or not but that can could would should may might will
sample samples specimen specimens region regions value values case cases type types size sizes level levels field fields form formation formed function related relationship associated evaluate evaluated examine examined explore explored discuss discussed suggest suggests suggested
combined combine single multiple several many most more less both some other others same similar particularly especially often typically able allow allows lead leads led make made well-known known order useful use-case change changes changed occur occurs occurred presence
local near critical direct directly make determine determined quantify quantified characterise characterised characterize characterized reported report respect terms about only very up out if then than so no nor all any each few per et al fig nm um mm mu sub sup inf italic i ii iii x y z geometrically ti feature scale conventional area factor controlled usepackage abstract necessary documentclass begin end document amsmath amssymb wasysym amsfonts mathrsfs upgreek setlength oddsidemargin pt minimal deposit component components state engineering variation control structural necessary system rate density boundary metal along addition general average total based given highly widely good better best enhanced improved reduced existing previous current future known since first-time'''.split())
us={'behaviour':'behaviour','characterisation':'characterization','characterise':'characterize','modelling':'modelling','modeling':'modelling','analyse':'analyze','polarisation':'polarization','crystallisation':'crystallization','localisation':'localization','localised':'localized','ionisation':'ionization','optimisation':'optimization','visualisation':'visualization','recrystallisation':'recrystallization','aluminum':'aluminum','aluminium':'aluminum','sulfide':'sulphide','behavior':'behaviour','color':'colour'}
forms=collections.defaultdict(collections.Counter)
for t in tok:
    l=t.lower().strip('-_')
    l=us.get(l,l)
    if len(l)<2 or l in stop: continue
    k=l
    if k.endswith('ies') and len(k)>4: k=k[:-3]+'y'
    elif k.endswith('s') and not k.endswith(('ss','us','is','ics')) and len(k)>3: k=k[:-1]
    if k in stop: continue
    k={'deform':'deformation','deformed':'deformation','microstructural':'microstructure','mechanical':'mechanical','crystallographic':'crystallography','indented':'indentation','twinning':'twin','zircaloy-4':'zircaloy','ebsd':'ebsd'}.get(k,k)
    shown=us.get(t.lower(),t)
    if k!=shown.lower(): shown=k
    elif t.isupper() or any(ch.isupper() for ch in t[1:]): shown=t
    else: shown=k
    forms[k][shown]+=1
freq={}
special={'ebsd':'EBSD','hr-ebsd':'HR-EBSD','dic':'DIC','fib':'FIB','sem':'SEM','ecci':'ECCI','tem':'TEM','zircaloy':'Zircaloy','ti-6al-4v':'Ti-6Al-4V','kikuchi':'Kikuchi','cu':'Cu','sn':'Sn','gnd':'GND','channeling':'channelling','hcp':'HCP'}
for k,v in forms.items():
    w=special.get(k) or {'channeling':'channelling'}.get(v.most_common(1)[0][0],v.most_common(1)[0][0])
    w=w.replace('_',' ')
    freq[w]=freq.get(w,0)+sum(v.values())
top=sorted(freq.items(),key=lambda x:-x[1])[:130]
print([f'{w}:{n}' for w,n in top[:100]])
def colour(word,font_size,**kw):
    r=random.Random(word).random()
    return '#c62f2f' if r<.34 else '#212121' if r<.67 else '#5c5c5c'
for name,w,h,n,mx,mn in (('wide',2000,620,100,150,20),('narrow',900,820,65,140,26)):
    wc=WordCloud(width=w,height=h,font_path='ss.ttf',background_color='white',max_words=n,prefer_horizontal=1.0,relative_scaling=.4,max_font_size=mx,min_font_size=mn,margin=8,random_state=7,collocations=False).generate_from_frequencies(dict(top))
    wc.recolor(color_func=colour); wc.to_image().save(f'wordcloud-{name}.webp',quality=90,method=6); print(name,len(wc.layout_))
