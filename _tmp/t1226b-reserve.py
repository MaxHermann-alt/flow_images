import json,os,datetime,zoneinfo,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/')
d=json.loads(urllib.request.urlopen(sys.argv[1]).read().decode('utf-8'))
now=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Vienna')); D=now.strftime('%Y-%m-%d'); T=now.strftime('%H:%M')
def wr(p,obj):
  tmp=p+'.tmp'; open(tmp,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(tmp,p)
R='spub-test-1226b'
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
rs=l['ideas']['4-known-motive-in-nature']['runs']
if not any(x.get('run')==R for x in rs): rs.append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':R,'spub':True,'motives':d['sb'],'palettes':d['sbp'],'board':'Environments'}); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
if not any(x.get('run')==R for x in l['runs']): l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':R,'spub':True,'motives':d['rw'],'refs':['rw batch1 01 02 03 05 06 12 17 20','batch2 10 11 15 07 08 09 13 14'],'palettes':d['rwp']}); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
if not any(x.get('run')==R for x in l['runs']): l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':R,'spub':True,'motives':d['qa'],'boards':d['qab'],'palettes':d['qap'],'refs':['qa batch1 07 09 12 14 11 15 13 05','batch2 07 12 14 09 03 11 05 01 15']}); wr(p,l)
wr(P+'state/account-lock.json',{'holder':R,'account':'smallbefore','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
for f in ['smallbefore/motives-log.json','roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); rs=l['ideas']['4-known-motive-in-nature']['runs'] if 'ideas' in l else l['runs']; print(f,rs[-1]['run'],rs[-1]['status'],len(rs[-1]['motives']))
print(open(P+'state/account-lock.json').read())
