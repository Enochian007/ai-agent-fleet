import json,urllib.request,urllib.parse,time,sys
qs=json.load(open('queries.json'))
out={}
def get(q,yt):
    u='https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=au&q='+urllib.parse.quote(q)+('&ds=yt' if yt else '')
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
        return json.loads(r)[1]
    except Exception as e: return 'ERR '+str(e)
for slug,ql in qs.items():
    out[slug]={}
    for q in ql:
        out[slug][q]={'google':get(q,False),'youtube':get(q,True)}; time.sleep(0.3)
json.dump({'fetched_at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'gl':'au','results':out},open('autocomplete.json','w'),indent=1)
for s,d in out.items():
    print('##',s)
    for q,v in d.items(): print(' ',q,'| G:',v['google'][:6] if isinstance(v['google'],list) else v['google'],'| YT:',v['youtube'][:6] if isinstance(v['youtube'],list) else v['youtube'])
