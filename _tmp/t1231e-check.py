import json,re,difflib
U='/mnt/user-data/uploads/pin_improv/'
d=json.load(open('t1231e-sets.json'))
key=lambda s:' '.join(re.sub(r'[^a-z0-9 ]',' ',s.lower().split('|')[0]).split())
sb=json.load(open(U+'smallbefore/motives-log.json'))
old_sb=[(k,key(m)) for k,v in sb['ideas'].items() for r in v['runs'] for m in r.get('motives',[])]
def rep(new,old):
  hits=[]
  for m in new:
    a=key(m)
    for k,b in old:
      if a==b or difflib.SequenceMatcher(None,a,b).ratio()>0.8: hits.append([m[:50],k]); break
  return hits
def runs(p):
  l=json.load(open(U+p)); return [('x',key(m)) for r in l['runs'] for m in r.get('motives',[])], l
o_rw,lrw=runs('roomwise/motives-log.json'); o_qa,lqa=runs('quietambition/motives-log.json')
print('sb hits',rep(d['sb']['char']['motives']+d['sb']['env']['motives'],old_sb))
print('rw hits',rep(d['rw']['motives'],o_rw)); print('qa hits',rep(d['qa']['motives'],o_qa))
envs=[r[2] for r in d['qa']['full']]; oldenv=set(m.split('|')[1].strip().lower() for r in lqa['runs'] for m in r.get('motives',[]) if m.count('|')>=1)
print('qa env dup in run',len(envs)-len(set(envs)),'vs log',[e for e in envs if e.lower() in oldenv])
WARM=('red','vermilion','orange','amber','gold','brown','rust','terracotta','copper','peach','cream','persimmon','coral','sand','ochre','yellow','bronze','brass','honey','sodium')
COOL=('blue','teal','navy','indigo','cyan','jade','green','sage','moss','slate','mint','lavender','violet','purple','plum','grey','gray','silver','ice','charcoal')
def dom(p):
  m=re.match(r'\s*(.+?)\s+dominant',p.lower()); return m.group(1) if m else ''
def temp(x):
  w=any(y in x for y in WARM); c=any(y in x for y in COOL); return 'warm' if w and not c else 'cool' if c and not w else 'mixed'
def pal(P,name):
  doms=[dom(p) for p in P]; errs=[]; n=len(P)
  for i,p in enumerate(P,1):
    if not all(k in p.lower() for k in ('dominant','supporting','accent')): errs.append('roles %d'%i)
    if re.search(r'neon everywhere|hyper.?saturated|\bhdr\b|rainbow|vivid|oversaturated',p.lower()): errs.append('banned %d'%i)
  for i in range(1,n):
    if doms[i]==doms[i-1]: errs.append('same dom %d'%i)
  dist=len(set(doms))
  if dist<(4 if n<=8 else 5): errs.append('distinct %d'%dist)
  t=[temp(x) for x in doms]
  if t.count('warm')<3*n//8: errs.append('warm %d'%t.count('warm'))
  if t.count('cool')<2*n//8: errs.append('cool %d'%t.count('cool'))
  print(name,dist,''.join(x[0] for x in t),errs)
pal(d['sb']['char']['palettes'],'sbchar'); pal(d['sb']['env']['palettes'],'sbenv')
for k in ['rw','qa']:
  pal(d[k]['palettes'][:10],k+'1'); pal(d[k]['palettes'][10:],k+'2')
tw=set(w.upper() for k,v in sb['ideas'].items() for r in v['runs'] for w in r.get('title_words',[]))
print('tw reused',[w for w in d['sb']['char']['title_words'] if w in tw])
