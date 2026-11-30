import re
IN="g6_info_exec_input.md"; OUT="g6_info_exec_output.md"

def expand(tok):
    tok=tok.strip().replace("L","")
    if "-" in tok:
        a,b=tok.split("-",1)
        a=int(a.strip()); b=int(b.strip().replace("L",""))
        return list(range(a,b+1))
    return [int(tok)]

def refs_from_text(txt):
    out=set()
    for part in txt.split(";"):
        part=part.strip()
        m=re.match(r"(M\d\d)\b(.*)",part)
        if not m: continue
        man=m.group(1); rest=m.group(2)
        for t in rest.split(","):
            t=t.strip()
            t=re.sub(r"\s*IT\s*","",t)
            if re.match(r"^L?\d+(-L?\d+)?$",t):
                for n in expand(t): out.add((man,n))
    return out

# input
inp={}; code=None; in_lines=0; total_items=0
for line in open(IN,encoding="utf-8"):
    line=line.rstrip("\n")
    if line.startswith("## "):
        code=line[3:].strip(); inp.setdefault(code,set()); continue
    if line.startswith("- ["):
        in_lines+=1; total_items+=1
        m=re.search(r"\(([^()]*)\)$",line)
        refs=m.group(1)
        man=re.match(r"- \[(M\d\d)",line).group(1)
        for t in refs.split(","):
            t=t.strip()
            if re.match(r"^L\d+(-L?\d+)?$",t):
                for n in expand(t): inp[code].add((man,n))
print("input task lines:",total_items)
for c in inp: print(" input",c,len(inp[c]),"ref pairs")

# output
out_sections=[]  # (kind, title, [bullets])
cur_code=None; cur=None
for line in open(OUT,encoding="utf-8"):
    line=line.rstrip("\n")
    if line.startswith("# "):
        cur_code=line[2:].split("—")[0].strip(); cur=None; continue
    if line.startswith("## "):
        title=line[3:]
        cur={"code":cur_code,"title":title,"items":[]}
        out_sections.append(cur); continue
    if line.startswith("- ") and cur is not None:
        cur["items"].append(line[2:])

problems=[]
cov={"INFO":set(),"EXEC":set()}
misf=set()
bullets=0
for s in out_sections:
    t=s["title"]
    for it in s["items"]:
        bullets+=1
        br=re.findall(r"\[([^\]]*)\]",it)
        refs=set()
        for b in br: refs|=refs_from_text(b)
        if t.startswith("MISFILED") or t.startswith("DROPPED"):
            misf|=refs
        else:
            cov[s["code"]]|=refs
        words=re.sub(r"\[[^\]]*\]","",it).replace("(IT)","").split()
        if len(words)>25: problems.append(("LONG",len(words),it[:90]))
        if "(IT)" in it and s["code"]=="INFO" and not t.startswith("IT,"):
            problems.append(("IT-not-in-IT-section",it[:90]))
        if (not "(IT)" in it) and t.startswith("IT,"):
            problems.append(("IT-section-no-flag",it[:90]))
print("output bullets:",bullets)
for c in ["INFO","EXEC"]:
    missing=inp[c]-cov[c]; extra=cov[c]-inp[c]
    print(c,"missing:",sorted(missing)[:50],"extra:",sorted(extra)[:50])
allin=set().union(*inp.values())
allout=cov["INFO"]|cov["EXEC"]|misf
print("union missing:",sorted(allin-allout)[:50]," extra:",sorted(allout-allin)[:50])
for p in problems: print("PROBLEM",p)

# fix counts in place
lines=open(OUT,encoding="utf-8").read().split("\n")
counts={}
key=None
for i,l in enumerate(lines):
    if l.startswith("## ") and not l.startswith("## MISFILED") and not l.startswith("## DROPPED"):
        key=i; counts[i]=0
    elif l.startswith("## "):
        key=None
    elif l.startswith("- ") and key is not None:
        counts[key]+=1
for i,n in counts.items():
    lines[i]=re.sub(r"\(\d+ tasks\)$",f"({n} tasks)",lines[i])
open(OUT,"w",encoding="utf-8").write("\n".join(lines))
print("sub-category counts:")
for i,n in counts.items(): print(" ",lines[i], )
