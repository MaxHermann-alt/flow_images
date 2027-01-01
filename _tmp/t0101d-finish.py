import json,os,datetime,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/'); B=sys.argv[1]; R='spub-test-0101d'
c=json.loads(urllib.request.urlopen(B+'/t0101d-confirm.json').read().decode('utf-8'))
sug=urllib.request.urlopen(B+'/t0101d-sug.txt').read().decode('utf-8')
def wr(p,obj):
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(t,p)
NOTE='CSV imported 2027-01-01 ~15:50 Vienna ("Hochladen erfolgreich!"), block 4 slots 17:00-21:45 Vienna (16:00-20:45 UTC), 15 min step, no shift'
def upd(rs,k):
  r=[x for x in rs if x.get('run')==R][-1]; v=c[k]
  r.update(status='published',generated=v['gen'],published=v['pub'],title='%d unique titles (e.g. "%s")'%(len(v['titles']),v['titles'][0]),titles=v['titles'],csv=v['csv'],commit=v['commit'],flow=v['flow'],held_back=v['held'],note=NOTE+'; hosted at flow_images commit '+v['commit'])
  if 'motives' in v: r['motives']=v['motives']
  if 'palettes' in v: r['palettes']=v['palettes']
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
upd(l['ideas']['9-fantasy-character-portraits']['runs'],'sbch'); upd(l['ideas']['7-monumental-stillness']['runs'],'sben'); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'qa'); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'rw'); wr(p,l)
p=P+'SUGGESTIONS.md'; s=open(p,encoding='utf-8').read()
if R+' ' not in s:
  s=s.replace('## Open\n','## Open\n'+sug+'\n\n',1) if '## Open\n' in s else s+'\n'+sug
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(s); os.replace(t,p)
wr(P+'state/account-lock.json',{'holder':'','account':'smallbefore','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
l=json.load(open(P+'smallbefore/motives-log.json',encoding='utf-8'))
for k in ['9-fantasy-character-portraits','7-monumental-stillness']:
  r=[x for x in l['ideas'][k]['runs'] if x.get('run')==R][-1]; print(k,r['status'],r['generated'],r['published'],r.get('title_words'))
for f in ['roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); r=[x for x in l['runs'] if x.get('run')==R][-1]; print(f,r['status'],r['generated'],r['published'],r.get('csv'))
print(open(P+'state/account-lock.json').read()); print('sug',R+' ' in open(P+'SUGGESTIONS.md',encoding='utf-8').read()); print(sorted(os.listdir(P+'spub-pin/csv'))[-3:])
import shutil
for f in ['spub-smallbefore-2027-01-01-1513.csv','spub-roomwise-2027-01-01-1513.csv','spub-quietambition-2027-01-01-1513.csv']:
  open(P+'spub-pin/csv/'+f,'wb').write(urllib.request.urlopen(B+'/csv0101d/'+f).read())
cf=json.load(open(P+'spub-pin/config.json',encoding='utf-8'))
if cf.get('hosting')!='github' or not cf.get('url_prefix'):
  cf['hosting']='github'; cf['url_prefix']='https://raw.githubusercontent.com/MaxHermann-alt/flow_images/'; wr(P+'spub-pin/config.json',cf)
print(sorted(os.listdir(P+'spub-pin/csv'))[-3:], cf.get('hosting'))
