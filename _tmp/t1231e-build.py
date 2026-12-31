import json,glob,os,shutil,secrets,re,datetime,zoneinfo,sys
# stage 1 (arg 'copy'): copy images into repo; stage 2 (arg SHA): rows with block-2 dates
S=json.load(open('t1231e-sets.json')); T=json.load(open('t1231e-texts.json'))
R='/home/claude/flow_images'; D='2026-12-31'; IN='/home/claude/spubpin/in-'
def find(acc,pre):
  m=[f for f in glob.glob(IN+acc+'/*') if os.path.basename(f).startswith(pre)]
  assert len(m)==1,(acc,pre,m); return m[0]
plan={'smallbefore':[],'roomwise':[],'quietambition':[]}
for i in range(10):
  plan['smallbefore'].append(('sb',T['sbch'][i],'Characters'))
  plan['smallbefore'].append(('sb',T['sben'][i],'Environments'))
for i in range(20):
  plan['roomwise'].append(('rw',T['rw'][i],S['rw']['boards'][i]))
  plan['quietambition'].append(('qa',T['qa'][i],S['qa']['boards'][i]))
tok=json.load(open('/home/claude/spubpin/tok.json')) if os.path.exists('/home/claude/spubpin/tok.json') else {a:''.join(c for c in secrets.token_urlsafe(12) if c.isalnum())[:10] for a in plan}
json.dump(tok,open('/home/claude/spubpin/tok.json','w'))
if sys.argv[1]=='copy':
  for a,rows in plan.items():
    d=f'{R}/{a}/{D}/{tok[a]}'; os.makedirs(d,exist_ok=True)
    for n,(acc,t,b) in enumerate(rows,1):
      dst=f'{d}/{n:02d}.jpg'; assert not os.path.exists(dst); shutil.copy(find(acc,t[0]),dst)
    print(a,len(os.listdir(d)))
else:
  sha=sys.argv[1]; vie=zoneinfo.ZoneInfo('Europe/Vienna'); start=datetime.datetime(2026,12,31,17,0,tzinfo=vie)
  now=datetime.datetime.now(datetime.timezone.utc); urls=[]; info={}
  for a,rows in plan.items():
    out=[]; st=start
    if st.astimezone(datetime.timezone.utc)<now+datetime.timedelta(minutes=15):
      st=(now+datetime.timedelta(minutes=15)).astimezone(vie); info[a+'_shift']=st.isoformat()
    for n,(acc,t,b) in enumerate(rows,1):
      u=f'https://raw.githubusercontent.com/MaxHermann-alt/flow_images/{sha}/{a}/{D}/{tok[a]}/{n:02d}.jpg'; urls.append({'url':u})
      p=(st+datetime.timedelta(minutes=15*(n-1))).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
      out.append({'Title':t[1],'Media URL':u,'Pinterest board':b,'Thumbnail':'','Description':t[2],'Link':'','Publish date':p,'Keywords':t[3]})
    json.dump(out,open(f'/home/claude/spubpin/rows-{a}.json','w'),ensure_ascii=False)
    info[a]=(out[0]['Publish date'],out[-1]['Publish date'])
  json.dump(urls,open('/home/claude/spubpin/urls.json','w')); print(json.dumps(info))
