import json,os,base64,datetime,zoneinfo
P=os.path.expanduser('~/mnt/pin_improv/')
d=json.load(open(os.path.expanduser('~/reserve.json')))
now=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Vienna')); D=now.strftime('%Y-%m-%d'); T=now.strftime('%H:%M')
def wr(p,obj):
  tmp=p+'.tmp'; open(tmp,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(tmp,p)
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
l['ideas']['9-fantasy-character-portraits']['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':'spub-test-1221b','spub':True,'motives':d['sb']}); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':'spub-test-1221b','spub':True,'motives':d['rw'],'refs':['rw batch1 01 02 05 06 12 17 19 20','batch2 10 11 15 09 13 14 16 18']}); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8'))
l['runs'].append({'date':D,'time':T,'status':'planned','generated':20,'published':0,'title':'','run':'spub-test-1221b','spub':True,'motives':d['qa'],'boards':d['qab'],'refs':['qa batch1 07 09 12 14 11 15 13 05','batch2 05 08 01 02 03 15 11 07']}); wr(p,l)
for f in ['smallbefore/motives-log.json','roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); rs=l['ideas']['9-fantasy-character-portraits']['runs'] if 'ideas' in l else l['runs']; print(f,rs[-1]['run'],rs[-1]['status'],len(rs[-1]['motives']))
