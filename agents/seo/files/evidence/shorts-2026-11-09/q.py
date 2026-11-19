import urllib.request,urllib.parse,json,time,sys
Q={
"ai-bad-at-maths":["why is ai bad at math","why does chatgpt get math wrong","ai bad at maths"],
"ai-code-security":["is ai generated code secure","ai code security","is ai written code safe"],
"ai-hallucinations":["why does ai hallucinate","ai hallucinations explained","why does chatgpt make things up"],
"ai-knowledge-cutoff":["does chatgpt know current events","chatgpt knowledge cutoff","can chatgpt access current news"],
"ai-phishing-no-typos":["ai phishing emails","how to spot ai phishing emails","ai phishing"],
"ai-summaries-miss-details":["are ai summaries accurate","ai summaries wrong","can i trust ai summary"],
"ai-sycophancy":["why does chatgpt agree with everything","ai sycophancy","why is chatgpt so agreeable"],
"ai-translation-limits":["is ai translation accurate","ai translation vs human translator","ai translation mistakes"],
"bigger-ai-not-always-better":["are bigger ai models better","small language models vs large","do more parameters make ai better"],
"content-credentials":["content credentials","what are content credentials","c2pa content credentials"],
"does-chatgpt-remember-you":["does chatgpt remember you","does chatgpt remember previous conversations","chatgpt memory settings"],
"fine-tuning-vs-prompting":["fine tuning vs prompting","fine tuning vs prompt engineering","do i need to fine tune llm"],
"how-ai-sees-images":["how does ai see images","how does ai recognize images","how do vision models work"],
"is-ai-conscious":["is ai conscious","is chatgpt conscious","can ai have feelings"],
"no-magic-prompt":["chatgpt prompt tips","best chatgpt prompts","how to write better prompts"],
"open-weights-vs-open-source":["open weights vs open source","open source ai vs open weights","is llama open source"],
"rag-explained":["what is rag in ai","rag explained","retrieval augmented generation explained"],
"spotting-deepfakes":["how to spot a deepfake","how to tell if a video is ai generated","deepfake detection"],
"voice-clone-scam-safe-word":["ai voice clone scam","family safe word scam","ai voice cloning scam how to protect yourself"],
"why-ai-answers-vary":["why does chatgpt give different answers","why does chatgpt give different answers to the same question","chatgpt temperature"],
}
out={}
def get(q,yt):
    u="https://suggestqueries.google.com/complete/search?client=firefox&"+("ds=yt&" if yt else "")+"q="+urllib.parse.quote(q)
    for i in range(3):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read().decode('utf-8','replace'))[1]
        except Exception as e:
            err=str(e);time.sleep(2)
    return "ERR "+err
for s,qs in Q.items():
    out[s]={}
    for q in qs:
        out[s][q]={"google":get(q,False),"youtube":get(q,True)};time.sleep(.4)
json.dump(out,open('autocomplete.json','w'),indent=1,ensure_ascii=False)
for s,d in out.items():
    print("##",s)
    for q,r in d.items(): print(" ",q,"| G:",r['google'][:5] if isinstance(r['google'],list) else r['google'],"| Y:",r['youtube'][:5] if isinstance(r['youtube'],list) else r['youtube'])
