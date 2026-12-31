#!/usr/bin/env python3
import argparse, csv, json, pathlib, re, sys
TEMPLATES=[
 "You do this every day. But what about {topic}?",
 "The biggest myth about {topic} is wrong.",
 "3 things about {topic} nobody told {audience}.",
 "Stop explaining {topic} like this. Do this instead.",
 "What if {topic} happened today?",
 "Nobody notices this detail in {topic}.",
 "{topic}: the part textbooks skip.",
 "Before phones, before cities — {topic} looked like this.",
 "You have 30 seconds. Here is {topic}, simply.",
 "Which side are you on: the old story of {topic}, or the real one?",
]
HINGLISH_TEMPLATES=[
 "Ruko, {topic} ke baare mein ye baat aapko koi nahi batayega.",
 "Sirf 30 second mein samjho: {topic} asal mein hai kya?",
 "{topic} par sabse badi galatfehmi yahi hai, aur sach kuch aur hai.",
 "Agar aap {audience} ho, to {topic} ki ye 3 baatein miss mat karna.",
 "Kya hoga agar {topic} kal sach ho jaye? Jawab hairan kar dega.",
]
CURIOSITY={"myth","wrong","nobody","secret","hidden","skip","instead","but","what if","stop","never","real","ruko","koi nahi","galatfehmi","sach","miss mat","hairan","asal"}
def score_hook(hook):
    words=hook.split(); score=40; reasons=[]
    if 6<=len(words)<=18: score+=15; reasons.append("good length for 3 seconds")
    elif len(words)>24: score-=15; reasons.append("too long to say in the opening")
    low=hook.lower()
    hits=[w for w in CURIOSITY if w in low]
    if hits: score+=min(20,8*len(hits)); reasons.append("curiosity: "+", ".join(hits))
    if re.search(r"\d",hook): score+=10; reasons.append("has a concrete number")
    if "?" in hook: score+=8; reasons.append("asks a question")
    if re.search(r"\byou\b|\byour\b|\baap\b|\btum\b",low): score+=10; reasons.append("speaks to the viewer")
    if len(set(words))<len(words)*0.7: score-=10; reasons.append("repeats words")
    return max(0,min(100,score)), reasons
def generate(topic,audience="beginners",count=8,language="en"):
    templates=HINGLISH_TEMPLATES if language=="hinglish" else TEMPLATES
    hooks=[t.format(topic=topic.strip().rstrip("."),audience=audience) for t in templates]
    ranked=sorted(((score_hook(h)[0],h) for h in hooks),reverse=True)
    return ranked[:count]
def load_history(path):
    p=pathlib.Path(path)
    if not p.exists(): return set()
    seen=set()
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        try:
            row=json.loads(line)
            seen.add((row.get("topic","").strip().rstrip(".").lower(),row.get("hook","").strip()))
        except json.JSONDecodeError:
            continue
    return seen
def append_history(path,topic,hooks):
    p=pathlib.Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("a",encoding="utf-8") as fh:
        for _,h in hooks:
            fh.write(json.dumps({"topic":topic.strip().rstrip(".").lower(),"hook":h.strip()})+"\n")
def main():
    p=argparse.ArgumentParser(description="Generate and score short-video hooks")
    p.add_argument("topic",nargs="?",help="video topic"); p.add_argument("--audience",default="beginners")
    p.add_argument("--count",type=int,default=None,help="how many hooks (default: up to 8, capped by template count)"); p.add_argument("--language",choices=["en","hinglish"],default="en",help="template language"); p.add_argument("--score",help="score one hook"); p.add_argument("--history",help="optional JSONL file to record and skip previously used hooks for the same topic"); p.add_argument("--json",action="store_true",help="output JSON"); p.add_argument("--csv",action="store_true",help="output CSV (score,hook) for spreadsheets")
    a=p.parse_args()
    if a.json and a.csv: p.error("--json and --csv cannot be combined; pick one output format")
    templates=HINGLISH_TEMPLATES if a.language=="hinglish" else TEMPLATES
    if a.count is None: a.count=min(8,len(templates))
    if not 1<=a.count<=len(templates): p.error(f"--count must be between 1 and {len(templates)}")
    if a.score:
        s,r=score_hook(a.score)
        if a.csv:
            w=csv.writer(sys.stdout); w.writerow(["score","hook","reasons"]); w.writerow([s,a.score,"; ".join(r)])
        elif a.json: print(json.dumps({"hook":a.score,"score":s,"reasons":r},indent=2))
        else: print(f"Score: {s}/100"); [print("-",x) for x in r]
        return
    if not a.topic: p.error("give a topic or --score")
    if a.history:
        seen=load_history(a.history)
        all_hooks=generate(a.topic,a.audience,len(templates),a.language)
        fresh=[(s,h) for s,h in all_hooks if (a.topic.strip().rstrip(".").lower(),h.strip()) not in seen]
        if len(fresh)<len(all_hooks):
            print(f"Skipped {len(all_hooks)-len(fresh)} hook(s) already in {a.history}",file=sys.stderr)
        results=fresh[:a.count]
        append_history(a.history,a.topic,results)
    else:
        results=generate(a.topic,a.audience,a.count,a.language)
    if a.csv:
        w=csv.writer(sys.stdout); w.writerow(["score","hook"])
        for s,h in results: w.writerow([s,h])
    elif a.json: print(json.dumps([{"score":s,"hook":h} for s,h in results],indent=2))
    else:
        for i,(s,h) in enumerate(results,1): print(f"{i}. [{s}] {h}")
if __name__=="__main__": main()
