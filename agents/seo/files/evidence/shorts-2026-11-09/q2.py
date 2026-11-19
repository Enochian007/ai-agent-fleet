import urllib.request,urllib.parse,json,time
qs=["ai voice scam","voice cloning scam","ai voice cloning scams","family emergency scam ai voice","safe word family ai","is ai code safe","ai generated code vulnerabilities","is ai generated code secure to use","chatgpt knowledge cutoff date","does chatgpt have access to current information","chatgpt training cutoff","bigger ai models better","small vs large language models","is ai translation better than human","can ai translate accurately","google translate accuracy","does chatgpt agree with everything you say","magic prompt chatgpt","chatgpt secret prompts","prompt engineering tips","is there a perfect prompt for chatgpt"]
out={}
def get(q,yt):
    u="https://suggestqueries.google.com/complete/search?client=firefox&"+("ds=yt&" if yt else "")+"q="+urllib.parse.quote(q)
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read().decode())[1]
    except Exception as e: return "ERR "+str(e)
for q in qs:
    out[q]={"google":get(q,False),"youtube":get(q,True)};print(q,"| G",out[q]['google'][:4],"| Y",out[q]['youtube'][:4]);time.sleep(.4)
json.dump(out,open('autocomplete2.json','w'),indent=1)
try:
    r=urllib.request.urlopen(urllib.request.Request("https://trends.google.com/trends/api/explore?hl=en-US&tz=-600&req=%7B%7D",headers={"User-Agent":"Mozilla/5.0"}),timeout=15);print("trends",r.status)
except Exception as e: print("trends",e)
