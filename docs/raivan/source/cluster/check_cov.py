import re,sys
out=open("g1_gov_metr_output.md").read()
n=re.sub(r"[L\s]","",out)
inp=open("g1_gov_metr_input.md").read().split("\n")
code=None; miss=[]
for i,l in enumerate(inp,1):
    if l.startswith("## "): code=l[3:].strip(); continue
    m=re.match(r"- \[(M\d\d)[^\]]*\] (.*) \((L[^()]*)\)\s*$",l)
    if not m: continue
    man,txt,refs=m.groups()
    key=man+re.sub(r"[L\s]","",refs)
    if key not in n: miss.append((i,code,man,refs,txt[:70]))
print("missing:",len(miss))
for x in miss: print(x)
