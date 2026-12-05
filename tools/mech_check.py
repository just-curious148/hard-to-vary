# tools/mech_check.py — narration linter for Hard to Vary scripts.
# Usage: python3 tools/mech_check.py <script.md> [--strict] [--against <previous-version.md>]
# Severity tags: [HARD] must be zero before a script moves on; [WARN] soft flag, read it aloud and decide
# (never a failure); [INFO] count only. Exit code is 0 unless --strict is given, then 1 when any [HARD]
# hit exists.
# Scope: only narration inside timestamped blocks is checked. Header, changelog, MOOD/IMAGE/CAPTION/
# LABEL/NOTE cues and everything after "## Pronunciation" are skipped.
import re,sys,collections
CUE=re.compile(r'^(IMAGE|DATE CARD|CAPTION|LABEL|NOTE|MUSIC|HOLD|MOOD|SFX|HTV lens)\b')
BLOCK=re.compile(r'^\[(\d\d:\d\d|TS)\]')
args=[a for a in sys.argv[1:] if not a.startswith('--')]
STRICT='--strict' in sys.argv
AGAINST=sys.argv[sys.argv.index('--against')+1] if '--against' in sys.argv else None
if AGAINST in args: args.remove(AGAINST)
path=args[0]
def parse(p):
    raw=open(p,encoding='utf-8').read().split('\n')
    has_blocks=any(BLOCK.match(l) for l in raw)
    lines=[];cues=[];blk=-1;inpron=False;seen=not has_blocks
    for n,ln in enumerate(raw,1):
        if ln.startswith('## Pronunciation'): inpron=True
        if inpron: continue
        if BLOCK.match(ln): blk+=1; seen=True; continue
        if not ln.strip() or ln.startswith(('#','[','-','Lowercase')) or not seen: continue
        (cues if CUE.match(ln) else lines).append((n,ln,blk))
    return lines,cues
lines,cues=parse(path)
# --against OLD.md: report only hits on narration lines that are new or changed versus OLD.md (the drop-in/stitch gate: a changed
# paragraph is re-checked in full, so every hit inside it counts). Unchanged paragraphs of an already-approved or locked script stay silent.
CHANGED=None
if AGAINST:
    old={l for _,l,_ in parse(AGAINST)[0]}
    CHANGED={n for n,l,_ in lines if l not in old}|{n for n,l,_ in cues}
ABBR=re.compile(r'\b(et al|c|ca|St|Dr|Mr|Mrs|vs|No|approx|Fig|Ma|ka|kya)\.$')
def split_sents(text):
    out=[]
    for p in re.split(r'(?<=[.?!])\s+',text):
        if out and ABBR.search(out[-1]): out[-1]+=' '+p
        elif p.strip(): out.append(p.strip())
    return out
sents=[(n,s,b) for n,l,b in lines for s in split_sents(l)]
def edge(i):
    b=sents[i][2]
    return (i==0 or sents[i-1][2]!=b) or (i==len(sents)-1 or sents[i+1][2]!=b)
NUMW=set("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion half".split())
SIGNOFF={'Hard to Vary.','Exploring the best explanations we have.'}
def has_fact(s):
    ws=s.split()
    return s in SIGNOFF or bool(re.search(r'\d',s)) or any(w.strip('.,?!;"“”').lower() in NUMW for w in ws) or any(re.match(r'[A-Z]',w.strip('"“‘(')) for w in ws[1:])
R=collections.OrderedDict()
def add(name,sev,items): R[name]=(sev,items)
add('colons','HARD',[(n,l[:80]) for n,l,b in lines if ':' in l])
add('em/en dashes','HARD',[(n,l[:80]) for n,l,b in lines if re.search('[—–]',l) or ' - ' in l])
ep=r'\b(episode|video|part)\s+(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b|\bEP\s?\d|\b0\d\b'
add('episode numbers (narration)','HARD',[(n,l[:80]) for n,l,b in lines if re.search(ep,l,re.I)])
add('episode numbers (cues)','HARD',[(n,l[:100]) for n,l,b in cues if re.search(r'\b(episode|EP)\s?\d+|\bVIDEO\s+\d',l,re.I)])
# Hard bans: announcer scaffolding, weasel candour (R7), and indisputable cliche tells only. Context-dependent English words
# (crucial, pivotal, journey, actually, whisper, ghost, survived, lasted) are no longer hard bans; see WARN watch list below.
ban=["here's the catch","this is what they thought","the story writes itself","here's the detail","honest","honestly","the truth is","be fair","to be fair","the simple version",
     "delve","tapestry","testament","unravel","by the end of this video","in this video","think about what that means","here's the thing","let's be blunt",
     "here the scholars split","now the twist","deutsch","beginning of infinity"]
add('banned phrases (A1 adds: "here the scholars split", "now the twist")','HARD',[(n,b,l[:60]) for n,l,k in lines for b in ban if re.search(r'\b'+re.escape(b).replace("'","['’]")+r'\b',l,re.I)])
add('A2 template openers: "Start with / Begin with / Let\'s start" (not "look first at")','HARD',
    [(n,s[:70]) for n,s,b in sents if re.search(r"(?:^|[,;:]\s+)(?:start|begin)\s+with\b|\blet['’]s\s+(?:start|begin)\b",s,re.I)])
# A2: "look first at" is allowed only when it points at a graphic on screen. Heuristic: the block needs an IMAGE cue naming a MAP or DIAGRAM.
GRAPHIC={c[2] for c in cues if c[1].startswith('IMAGE') and re.search(r'MAP|DIAGRAM|CHART|TREE|TIMELINE',c[1],re.I)}
add('A2 "look first at" with no map/diagram cue in the same block (allowed only for an on-screen graphic)','WARN',
    [(n,s[:80]) for n,s,b in sents if re.search(r'\blook first at\b',s,re.I) and b not in GRAPHIC])
add('C9 bare "Even so," (name the concession or cut)','HARD',[(n,s[:70]) for n,s,b in sents if re.match(r'Even so\b',s)])
JNAT=r'\b(?:in|from|by|for|at|to|of)\s+(?:Nature|Cell|Science)\b(?!\s+(?:Communications|Genetics|Ecology|Human|Reviews|Methods|Biotechnology|Medicine|Neuroscience|Geoscience|Cell|Biology|Chemical|Immunology|Aging|Metabolism|Climate|Plants|Microbiology|Structural|Advances|Translational|Signaling|Robotics))'
add('E1 journal homophone: bare "in Nature" / "in Cell" / "in Science" (use "in the journal Nature" or "a Nature study")','HARD',
    [(n,s[:90]) for n,s,b in sents if re.search(JNAT,s)])
add('D audience guesses ("for many viewers", "our viewers", "many of you")','HARD',
    [(n,s[:80]) for n,s,b in sents if re.search(r"\b(?:for (?:many|most|some) (?:viewers|listeners)|(?:many|most|some|our) viewers|many of you|most of you)\b",s,re.I)])
add('D "most people" (may be a literal fact; check it is not an audience guess)','WARN',[(n,s[:80]) for n,s,b in sents if re.search(r'\bmost people\b',s,re.I)])
add('A3 coy teases ("will matter later", "we\'ll reach it last", "hold on to those")','HARD',
    [(n,s[:90]) for n,s,b in sents if re.search(r"\bmatters? later\b|\bwe(?:'ll|’ll| will) (?:reach|go|get) (?:to )?(?:it|there|that|this) last\b|\bhold on to (?:that|those|this|these|it|them)\b",s,re.I)])
PTR=r"\b(?:come|get|circle|go) back to\b|\bwe(?:'ll|’ll| will) (?:return|get) to\b|\bmore on (?:that|this|it) later\b|\blater (?:in|on) (?:the|this) (?:video|story)\b"
ptr=[(n,s[:90]) for n,s,b in sents for _ in re.findall(PTR,s,re.I)]
add(f'A3 forward pointers: {len(ptr)} found (allowed: at most 1 per script, plain, with its concrete reason; flagged only above 1)','WARN',ptr if len(ptr)>1 else [])
add('R5 calls-it frames (at most 1 attribution frame per script; tier-B naming does not count)','INFO',[(n,l[:100]) for n,l,b in lines if re.search(r'\bcall(s|ed)?\b',l,re.I)])
add('"So" openers','INFO',[(n,s[:60]) for n,s,b in sents if re.match(r'So\b',s)])
add('"And" openers','INFO',[(n,s[:60]) for n,s,b in sents if re.match(r'And\b',s)])
add('"And so" sentence turn (a mid-sentence "and so" or "and so far" is fine)','WARN',[(n,s[:70]) for n,s,b in sents if re.match(r'And so\b(?!\s+(?:far|on|forth)\b)',s)])
# R2+R4+R12 merged cut empty setup lines, never compress a real claim into shorthand. A short sentence that carries a
# number, a name or a claim is NOT penalized. Heuristic candidates only; the human read ("complete sense heard alone") decides.
add('Short-line candidates: <=7 words at a block edge (or <=4 words anywhere), no number or name (empty pivot or cryptic shorthand?)','WARN',
    [(n,s) for i,(n,s,b) in enumerate(sents) if len(s.split())<=7 and not has_fact(s) and not s.endswith('?') and (edge(i) or len(s.split())<=4)])
add('Pivot candidates: 8-12 words at a block edge, starts with This/That/Here/Now/Which/It/These/Those, no number or name','WARN',
    [(n,s[:90]) for i,(n,s,b) in enumerate(sents) if 8<=len(s.split())<=12 and edge(i) and re.match(r'(This|That|Here|Now|Which|It|These|Those)\b',s) and not has_fact(s)])
add('C8 long sentences: 35+ spoken words (read aloud once, look for nested clauses)','WARN',[(n,f'{len(s.split())}w',s[:60]) for n,s,b in sents if len(s.split())>=35])
txt=' '.join(l for _,l,_ in lines)
kc=len(re.findall(r'\bkey\b',txt,re.I)); rc=len(re.findall(r'\breal\b',txt,re.I))
add(f'Q6 soft cap 1-2 per script: "key" x{kc}, "real" x{rc} (is the bare noun cleaner?)','WARN',
    [(0,w,c) for w,c in (('key',kc),('real',rc)) if c>2])
HEDGE=r"\b(?:might|may|could|would|can)\s+(?:possibly|perhaps|maybe)\b|\b(?:perhaps|maybe|possibly)\s+(?:perhaps|maybe|possibly)\b|\b(?:probably|likely)\s+(?:perhaps|maybe|possibly)\b|\b(?:perhaps|maybe)\s+(?:might|may|could)\b"
add('Q10 redundant double-hedge ("might possibly"); evidence-based hedges stay','WARN',[(n,s[:90]) for n,s,b in sents if re.search(HEDGE,s,re.I)])
add('E1 other bare "Nature"/"Cell" as a subject (e.g. "Nature reported")','WARN',
    [(n,s[:80]) for n,s,b in sents if re.search(r'(?:^|[.,;]\s*|\b(?:that|and|while|but)\s+)(?:Nature|Cell)\s+(?:reported|published|showed|found|wrote|ran)\b',s)])
JA=[(r'\bsurvived?\b','survive'),(r'\blasted\b|\bmade it last\b','last'),(r'\bwhispers?\b|\bwhispered\b','whisper'),(r'\bghosts?\b(?!\s+(?:lineage|population|archaic|ancest))','ghost')]
add('R8 watch (literal use is fine; flag only literary-arc or agency for bones/DNA): survive, last, whisper, ghost','WARN',
    [(n,w,s[:70]) for n,s,b in sents for rx,w in JA if re.search(rx,s,re.I)])
add('B4 agency for evidence ("would not come", "looks back at us", "has/have spoken" of bones or DNA, "had no DNA to give")','HARD',
    [(n,s[:90]) for n,s,b in sents if re.search(r"\bwould not come\b|\blooks? back at us\b|\bhad no DNA to give\b|\b(?:DNA|genome|skull|bones?|skeletons?|teeth|tooth|fossil|protein)s?\b[^.]{0,40}\b(?:has|have) spoken\b",s,re.I)])
# C3 advisory heuristic (human check is authoritative): a demonstrative whose noun was not spoken in the previous two sentences or earlier in the same sentence.
def lemn(w):
    w=w.lower()
    for suf in ("ing","ed","es","s"):
        if w.endswith(suf) and len(w)-len(suf)>=3: w=w[:-len(suf)]; break
    return w[:-1] if len(w)>4 and w.endswith('e') else w
FUNC=set("have were been that with from also this they them then than there their being into over only just very more most some such many much other another about after before because which while where would could should might".split())
DEM=re.compile(r"\b(?:those|these)\s+([a-z]{4,})(?:\s+([a-z]{4,}))?",re.I)
fl=[]
for i,(n,s,b) in enumerate(sents):
    for m in DEM.finditer(s):
        ws=[w.lower() for w in m.groups() if w and w.lower() not in FUNC and w.lower() not in NUMW]
        if not ws: continue
        ctx=' '.join([sents[k][1] for k in range(max(0,i-2),i)]+[s[:m.start()]]).lower()
        ctxl={lemn(w) for w in re.findall(r"[a-z']+",ctx)}
        if all(lemn(w) not in ctxl and lemn(w)[:5] not in {c[:5] for c in ctxl} for w in ws): fl.append((n,m.group(0),s[:70]))
add('C3 floating-referent candidates ("those/these + noun" with the noun not spoken in the last two sentences; advisory, the paragraph read decides)','WARN',fl)
tot={'HARD':0,'WARN':0}
if CHANGED is not None:
    print(f'# --against {AGAINST}: {len({n for n,l,_ in lines if n in CHANGED})} changed or new narration lines; hits elsewhere are not shown')
    for k,(sev,v) in list(R.items()):
        R[k]=(sev,[x for x in v if x[0]==0 or x[0] in CHANGED])
for k,(sev,v) in R.items():
    print(f'## [{sev}] {k}: {len(v)}')
    if sev!='INFO' or len(v)<=12:
        for x in v: print('   ',x)
    if sev in tot: tot[sev]+=len(v)
print(f"SUMMARY hard={tot['HARD']} warn={tot['WARN']} (warn items are read-aloud flags, never failures)")
if STRICT and tot['HARD']: sys.exit(1)
