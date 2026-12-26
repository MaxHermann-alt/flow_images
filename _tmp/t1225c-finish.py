import json,os,datetime,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/'); B=sys.argv[1]; R='spub-test-1225c'
c=json.loads(urllib.request.urlopen(B+'/t1225c-confirm.json').read().decode('utf-8'))
sug=urllib.request.urlopen(B+'/t1225c-sug.txt').read().decode('utf-8')
def wr(p,obj):
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(t,p)
def upd(rs,k,gen):
  r=[x for x in rs if x.get('run')==R][-1]; v=c[k]
  r.update(status='published',generated=gen,published=v['pub'],title='20 unique titles (e.g. "%s")'%v['titles'][0],titles=v['titles'],csv=v['csv'],commit=v['commit'],flow=v['flow'],note='CSV imported 2026-12-25 ~10:40 Vienna, scheduled 12:00-16:45 ("Hochladen erfolgreich!"); hosted at flow_images commit '+v['commit']+'; '+v['note'])
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['ideas']['9-fantasy-character-portraits']['runs'],'sb',20); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'qa',20); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'rw',20); wr(p,l)
os.makedirs(P+'spub-pin/csv',exist_ok=True)
for k in c:
  data=urllib.request.urlopen(B+'/csv1225c/'+c[k]['csv']).read(); open(P+'spub-pin/csv/'+c[k]['csv'],'wb').write(data)
p=P+'SUGGESTIONS.md'; s=open(p,encoding='utf-8').read()
if R+' ' not in s:
  s=s.replace('## Open\n','## Open\n'+sug+'\n',1) if '## Open\n' in s else s+'\n'+sug
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(s); os.replace(t,p)
wr(P+'state/account-lock.json',{'holder':'','account':'smallbefore','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
for f in ['smallbefore/motives-log.json','roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); rs=l['ideas']['9-fantasy-character-portraits']['runs'] if 'ideas' in l else l['runs']; r=rs[-1]; print(f,r['run'],r['status'],r['published'],r['csv'])
print(open(P+'state/account-lock.json').read()); print('sug',R+' ' in open(P+'SUGGESTIONS.md',encoding='utf-8').read()); print(sorted(os.listdir(P+'spub-pin/csv'))[-3:])
