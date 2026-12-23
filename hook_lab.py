#!/usr/bin/env python3
import argparse, json, re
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
CURIOSITY={"myth","wrong","nobody","secret","hidden","skip","instead","but","what if","stop","never","real"}
def score_hook(hook):
    words=hook.split(); score=40; reasons=[]
    if 6<=len(words)<=18: score+=15; reasons.append("good length for 3 seconds")
    elif len(words)>24: score-=15; reasons.append("too long to say in the opening")
    low=hook.lower()
    hits=[w for w in CURIOSITY if w in low]
    if hits: score+=min(20,8*len(hits)); reasons.append("curiosity: "+", ".join(hits))
    if re.search(r"\d",hook): score+=10; reasons.append("has a concrete number")
    if "?" in hook: score+=8; reasons.append("asks a question")
    if re.search(r"\byou\b|\byour\b",low): score+=10; reasons.append("speaks to the viewer")
    if len(set(words))<len(words)*0.7: score-=10; reasons.append("repeats words")
    return max(0,min(100,score)), reasons
def generate(topic,audience="beginners",count=8):
    hooks=[t.format(topic=topic.strip().rstrip("."),audience=audience) for t in TEMPLATES]
    ranked=sorted(((score_hook(h)[0],h) for h in hooks),reverse=True)
    return ranked[:count]
def main():
    p=argparse.ArgumentParser(description="Generate and score short-video hooks")
    p.add_argument("topic",nargs="?",help="video topic"); p.add_argument("--audience",default="beginners")
    p.add_argument("--count",type=int,default=8); p.add_argument("--score",help="score one hook"); p.add_argument("--json",action="store_true",help="output JSON")
    a=p.parse_args()
    if not 1<=a.count<=len(TEMPLATES): p.error(f"--count must be between 1 and {len(TEMPLATES)}")
    if a.score:
        s,r=score_hook(a.score)
        if a.json: print(json.dumps({"hook":a.score,"score":s,"reasons":r},indent=2))
        else: print(f"Score: {s}/100"); [print("-",x) for x in r]
        return
    if not a.topic: p.error("give a topic or --score")
    results=generate(a.topic,a.audience,a.count)
    if a.json: print(json.dumps([{"score":s,"hook":h} for s,h in results],indent=2))
    else:
        for i,(s,h) in enumerate(results,1): print(f"{i}. [{s}] {h}")
if __name__=="__main__": main()
