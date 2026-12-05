# tools/prose_check.py — advisory prose fingerprint counts for Hard to Vary scripts.
# Usage: python3 tools/prose_check.py <script.md> [--against <previous-version.md>]
# Advisory counts only (exit code 0). "So" openers, "And so" and "Here's the" turns are counted
# once, in mech_check.py, so they are not double-counted here.
# R6 flags only an identical lemma in adjacent sentences, never a topic noun.
import re,sys,collections
CUE=re.compile(r'^(IMAGE|DATE CARD|CAPTION|LABEL|NOTE|MUSIC|HOLD|MOOD|SFX|HTV lens)\b')
BLOCKM=re.compile(r'^\[(\d\d:\d\d|TS)\]')
STOP=set("the a an and or of to in on at for from with by as is are was were be been it its this that these those he his him she her they their them we our you your i not no but if so than then there which who whom what when where why how one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion bce about some most more any all each other only also still even into out up down over under same such can can't could would may might has have had do does did own just like very before after first last here later again while whether because between through during since until across around another every both many much few several often never always today now once already yet though however although instead rather perhaps maybe really".split())
def lem(w):
    w=w.lower().replace("’","'")
    for suf in ("'s","ing","ed","es","s"):
        if w.endswith(suf) and len(w)-len(suf)>=3: w=w[:-len(suf)]; break
    return w[:-1] if len(w)>4 and w.endswith('e') else w
STOPL={lem(w) for w in STOP}
def blocks(path):
    raw=open(path,encoding='utf-8').read().split('\n'); out=[];cur=None
    for ln in raw:
        if ln.startswith('## Pronunciation'):break
        if BLOCKM.match(ln):cur=[];out.append(cur);continue
        if cur is not None and ln.strip() and not CUE.match(ln) and not ln.startswith(('#','[','-','Lowercase')):cur.append(ln)
    return [' '.join(b) for b in out if b]
ARGS=[a for a in sys.argv[1:] if not a.startswith('--')]
AGAINST=sys.argv[sys.argv.index('--against')+1] if '--against' in sys.argv else None
if AGAINST in ARGS: ARGS.remove(AGAINST)
SCRIPT=ARGS[0]
B=blocks(SCRIPT)
CHBLK=None
if AGAINST:
    oldb=set(blocks(AGAINST)); CHBLK={i for i,b in enumerate(B) if b not in oldb}
C=collections.Counter()
SENTS=[]   # (block index, sentence)
for i,b in enumerate(B):
    sents=[s for s in re.split(r'(?<=[.?!])\s+',b) if s]
    SENTS+=[(i,s) for s in sents]
    if re.search(r"\bnot\b[^.]{0,50}[.,]\s*(it|they)('s| is| are)?\b",b,re.I) or re.search(r"\bnot [a-z]+\. [A-Z]",b): C['not X, Y']+=1
    C['triples (X, Y(,) and Z)']+=len(re.findall(r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+",b))
    run=0;mx=0
    for s in sents:
        run=run+1 if len(s.split())<=6 else 0; mx=max(mx,run)
    if mx>=3: C['short-punch stacks (3+ sentences <=6 words)']+=1
    qs=[k for k,s in enumerate(sents) if s.endswith('?')]
    if any(k<len(sents)-1 for k in qs): C['rhetorical Q answered in same block']+=1
# R6 (adjacent sentences, identical lemma, topic nouns excluded)
alltext=' '.join(s for _,s in SENTS)
words=re.findall(r"[A-Za-z’']+",alltext)
freq=collections.Counter(lem(w) for w in words if lem(w) not in STOPL and len(w)>=4)
heads=set()
for ln in open(SCRIPT,encoding='utf-8'):
    if ln.startswith('#'): heads|={lem(w) for w in re.findall(r"[A-Za-z’']+",ln)}
names=set()   # words capitalised mid-sentence anywhere in the narration are names (Harbin, Denisovan, Yamnaya...)
for _,s in SENTS:
    for w in re.findall(r"(?<=[a-z,;] )([A-Z][a-z’']+)",s): names.add(lem(w))
import os
TOPIC_MIN=int(os.environ.get("TOPIC_MIN","8"))
TOPIC={w for w,c in freq.items() if c>=TOPIC_MIN}|(heads-STOPL)|names
hits=[]
sw=[(i,s,{lem(w) for w in re.findall(r"[A-Za-z’']+",s) if len(w)>=4 and lem(w) not in STOPL and lem(w) not in TOPIC}) for i,s in SENTS]
for k in range(len(sw)-1):
    for w in sorted(sw[k][2]&sw[k+1][2]): hits.append((sw[k+1][0],w,sw[k+1][1][:70]))
if CHBLK is not None:
    hits=[h for h in hits if h[0] in CHBLK]; print(f'# --against {AGAINST}: {len(CHBLK)} changed or new blocks; R6 hits elsewhere are not shown')
print(dict(C))
print('R6 identical lemma in adjacent sentences (topic nouns excluded):',len(hits))
print('topic nouns excluded:',len(TOPIC))
print(sorted(collections.Counter(w for _,w,_ in hits).items(),key=lambda x:-x[1])[:40])
for h in hits[:30]: print('   ',h)
