import json,os,datetime,zoneinfo,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/')
d=json.loads(urllib.request.urlopen(sys.argv[1]).read().decode('utf-8'))
now=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Vienna')); D=now.strftime('%Y-%m-%d'); T=now.strftime('%H:%M')
def wr(p,obj):
  tmp=p+'.tmp'; open(tmp,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(tmp,p)
R='spub-test-1230a'
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
c=d['sb']['char']; e=d['sb']['env']
rs=l['ideas']['9-fantasy-character-portraits']['runs']
if not any(x.get('run')==R for x in rs): rs.append({'date':D,'time':T,'status':'planned','generated':10,'published':0,'title':'','run':R,'spub':True,'style':'temp-2026-12','title_words':c['title_words'],'board':'Characters','motives':c['motives'],'palettes':c['palettes'],'refs':['char-01','char-02','char-03','char-04']})
rs=l['ideas']['7-monumental-stillness']['runs']
if not any(x.get('run')==R for x in rs): rs.append({'date':D,'time':T,'status':'planned','generated':10,'published':0,'title':'','run':R,'spub':True,'style':'temp-2026-12','board':'Environments','motives':e['motives'],'palettes':e['palettes'],'refs':['envA-0%d'%i for i in range(1,9)]})
wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
if not any(x.get('run')==R for x in l['runs']): l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':R,'spub':True,'motives':d['rw']['motives'],'refs':['rw batch1 01 02 03 05 12 17 19 20','batch2 10 11 15 13 14 16 18 04'],'palettes':d['rw']['palettes'],'boards':d['rw']['boards']}); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
if not any(x.get('run')==R for x in l['runs']): l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':R,'spub':True,'motives':d['qa']['motives'],'boards':d['qa']['boards'],'palettes':d['qa']['palettes'],'refs':['qa batch1 07 09 12 14 06 11 15 13 05','batch2 07 12 14 09 03 11 05 01 15']}); wr(p,l)
wr(P+'state/account-lock.json',{'holder':R,'account':'smallbefore','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
l=json.load(open(P+'smallbefore/motives-log.json',encoding='utf-8'))
for k in ['9-fantasy-character-portraits','7-monumental-stillness']: r=l['ideas'][k]['runs'][-1]; print(k,r.get('run'),r['status'],len(r['motives']))
for f in ['roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); r=l['runs'][-1]; print(f,r['run'],r['status'],len(r['motives']))
print(open(P+'state/account-lock.json').read())
