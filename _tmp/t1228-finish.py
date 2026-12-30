import json,os,datetime,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/'); B=sys.argv[1]; R='spub-test-1228'; I='5-chilling-with-the-universe'
c=json.loads(urllib.request.urlopen(B+'/t1228-confirm.json').read().decode('utf-8'))
sug=urllib.request.urlopen(B+'/t1228-sug.txt').read().decode('utf-8')
def wr(p,obj):
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(t,p)
def upd(rs,k):
  r=[x for x in rs if x.get('run')==R][-1]; v=c[k]
  r.update(status='published',generated=20,published=v['pub'],title='20 unique titles (e.g. "%s")'%v['titles'][0],titles=v['titles'],csv=v['csv'],commit=v['commit'],flow=v['flow'],note='CSV imported 2026-12-28 ~00:37 Vienna ("Hochladen erfolgreich!"), scheduled 02:00-06:45 Vienna (01:00-05:45 UTC), 15 min step; hosted at flow_images commit '+v['commit']+'; Nano Banana 2.1; 0 held back')
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
r=[x for x in l['ideas'][I]['runs'] if x.get('run')==R][-1]; r.update(status='failed',generated=0,published=0,note='SmallBefore not listed under Deine Konten in Chrome (Pinterest was on AlmostMissed); skipped before any Flow generation'); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'qa'); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'rw'); wr(p,l)
os.makedirs(P+'spub-pin/csv',exist_ok=True)
for k in c:
  data=urllib.request.urlopen(B+'/csv1228/'+c[k]['csv']).read(); open(P+'spub-pin/csv/'+c[k]['csv'],'wb').write(data)
p=P+'SUGGESTIONS.md'; s=open(p,encoding='utf-8').read()
if R+' ' not in s:
  s=s.replace('## Open\n','## Open\n'+sug+'\n',1) if '## Open\n' in s else s+'\n'+sug
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(s); os.replace(t,p)
wr(P+'state/account-lock.json',{'holder':'','account':'almostmissed','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
for f in ['smallbefore/motives-log.json','roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); rs=l['ideas'][I]['runs'] if 'ideas' in l else l['runs']; r=[x for x in rs if x.get('run')==R][-1]; print(f,r['status'],r['generated'],r['published'],r.get('csv'))
print(open(P+'state/account-lock.json').read()); print('sug',R+' ' in open(P+'SUGGESTIONS.md',encoding='utf-8').read()); print(sorted(os.listdir(P+'spub-pin/csv'))[-3:])
