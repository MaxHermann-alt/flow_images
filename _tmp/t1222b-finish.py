import json,os,datetime,urllib.request,sys
P=os.path.expanduser('~/mnt/pin_improv/'); B=sys.argv[1]
c=json.loads(urllib.request.urlopen(B+'/t1222b-confirm.json').read().decode('utf-8'))
sug=urllib.request.urlopen(B+'/t1222b-sug.txt').read().decode('utf-8')
def wr(p,obj):
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))); os.replace(t,p)
def upd(rs,k):
  r=[x for x in rs if x.get('run')=='spub-test-1222b'][-1]; v=c[k]
  r.update(status='published',generated=20,published=20,title='20 unique titles (e.g. "%s")'%v['titles'][0],titles=v['titles'],csv=v['csv'],commit='78a4c0f',flow=v['flow'],note='CSV imported 2026-12-22 ~23:20 Vienna ("Hochladen erfolgreich!"), live count not yet verified; publish dates empty (immediate); hosted at flow_images commit 78a4c0f; '+v['note'])
p=P+'smallbefore/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['ideas']['8-supercar-in-the-universe']['runs'],'sb'); wr(p,l)
p=P+'roomwise/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'rw'); wr(p,l)
p=P+'quietambition/motives-log.json'; l=json.load(open(p,encoding='utf-8')); upd(l['runs'],'qa'); wr(p,l)
p=P+'SUGGESTIONS.md'; s=open(p,encoding='utf-8').read()
if 'spub-test-1222b ' not in s:
  s=s.replace('## Open\n','## Open\n'+sug+'\n',1) if '## Open\n' in s else s+'\n'+sug
  t=p+'.tmp'; open(t,'w',encoding='utf-8').write(s); os.replace(t,p)
wr(P+'state/account-lock.json',{'holder':'','account':'smallbefore','since':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')})
for f in ['smallbefore/motives-log.json','roomwise/motives-log.json','quietambition/motives-log.json']:
  l=json.load(open(P+f,encoding='utf-8')); rs=l['ideas']['8-supercar-in-the-universe']['runs'] if 'ideas' in l else l['runs']; r=rs[-1]; print(f,r['run'],r['status'],r['published'],r['csv'])
print(open(P+'state/account-lock.json').read()); print('sug','spub-test-1222b ' in open(P+'SUGGESTIONS.md',encoding='utf-8').read())
