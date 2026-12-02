import os,json,urllib.request,html
from collections import Counter
from pathlib import Path
user='Mathis1187'
def api(path):
    req=urllib.request.Request('https://api.github.com'+path,headers={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN'],'Accept':'application/vnd.github+json','User-Agent':'profile-dashboard'})
    with urllib.request.urlopen(req,timeout=30) as r:return json.load(r)
repos=[]
for page in range(1,101):
    batch=api(f'/users/{user}/repos?per_page=100&page={page}&type=owner');repos+=batch
    if len(batch)<100:break
repos=[r for r in repos if not r['fork']]
langs=Counter(r['language'] for r in repos if r['language'])
metrics=[('PUBLIC PROJECTS',len(repos)),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos)),('FOLLOWERS',api('/users/'+user)['followers'])]
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340"><rect width="900" height="340" rx="12" fill="#080810"/><path d="M12 65V12H888V65M12 275V328H888V275" fill="none" stroke="#d946ef"/><g font-family="monospace"><text x="32" y="40" fill="#00f0ff" font-size="18">LIVE REPOSITORY TELEMETRY</text>']
for i,(label,value) in enumerate(metrics):
    x=32+i*215;parts.append(f'<rect x="{x}" y="60" width="195" height="85" rx="5" fill="#191126" stroke="#7136a8"/><text x="{x+12}" y="83" fill="#c084fc" font-size="12">{label}</text><text x="{x+12}" y="125" fill="#fcee0a" font-size="30">{value}</text>')
parts.append('<text x="32" y="180" fill="#00f0ff" font-size="15">PRIMARY LANGUAGES / BY REPOSITORY COUNT</text>')
for i,(lang,n) in enumerate(langs.most_common(5)):
    y=207+i*23;w=round(540*n/max(1,sum(langs.values())));parts.append(f'<text x="32" y="{y+11}" fill="#e9d5ff" font-size="12">{html.escape(lang)}</text><rect x="180" y="{y}" width="540" height="12" rx="3" fill="#21132e"/><rect x="180" y="{y}" width="{w}" height="12" rx="3" fill="#d946ef"><animate attributeName="width" from="0" to="{w}" dur="1.2s" fill="freeze"/></rect><text x="740" y="{y+11}" fill="#00f0ff" font-size="12">{n}</text>')
parts.append('</g></svg>');Path('assets/analytics.svg').write_text(''.join(parts))
