import json, os, urllib.request, datetime, pathlib
root=pathlib.Path(__file__).resolve().parents[1]; user='Faizan-2419'; token=os.getenv('GH_TOKEN'); headers={'User-Agent':'intelligence-lab','Accept':'application/vnd.github+json'}
if token: headers['Authorization']='Bearer '+token
def get(url,body=None):
 return json.load(urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode() if body else None,headers={**headers,'Content-Type':'application/json'}),timeout=30))
repos=[]; page=1
while True:
 batch=get(f'https://api.github.com/users/{user}/repos?per_page=100&page={page}'); repos+=batch
 if len(batch)<100: break
 page+=1
langs={}; clean=[]
for r in repos:
 if r['fork']: continue
 for k,v in get(r['languages_url']).items(): langs[k]=langs.get(k,0)+v
 clean.append({k:r[k] for k in ['name','html_url','language','stargazers_count','updated_at','size']})
contrib=None
if token:
 try:
  q='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
  result=get('https://api.github.com/graphql',{'query':q,'variables':{'login':user}})
  cal=result['data']['user']['contributionsCollection']['contributionCalendar']; contrib=cal
 except Exception as e: print('Calendar unavailable:',e)
  
old=json.loads((root/'data/github.json').read_text()); contrib=contrib or old.get('contributions')
out={'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'repositories':clean,'languages':langs,'contributions':contrib,'metrics':{'public_repositories':len(repos),'owned_nonfork_repositories':len(clean),'stars':sum(r['stargazers_count'] for r in clean)}}
(root/'data/github.json').write_text(json.dumps(out,indent=2))
