# Created and owned by Shoukhin.
"""Offline rolling-maintenance wave planning."""
import argparse
from collections import Counter
import json

def identifier(x):
    if not isinstance(x,str) or not x.strip():raise ValueError("invalid ID")
    return x

def names(x):
    if not isinstance(x,list):raise ValueError("list required")
    out=[identifier(v) for v in x]
    if len(set(out))!=len(out):raise ValueError("duplicate ID")
    return out

def plan(nodes,minimums,targets,max_parallel):
    if not isinstance(nodes,list) or not isinstance(minimums,dict) or not minimums:
        raise ValueError("inventory and minimums required")
    if type(max_parallel) is not int or max_parallel<1:raise ValueError("invalid parallel limit")
    for k,v in minimums.items():
        identifier(k)
        if type(v) is not int or v<0:raise ValueError("invalid service minimum")
    inventory={};online=Counter()
    for n in nodes:
        if not isinstance(n,dict):raise ValueError("invalid node")
        name=identifier(n.get("id"));domain=identifier(n.get("domain"))
        services=names(n.get("services"));up=n.get("online")
        if name in inventory or type(up) is not bool or not set(services)<=minimums.keys():
            raise ValueError("invalid node or undeclared service")
        inventory[name]=(domain,services,up)
        if up:online.update(services)
    targets=names(targets)
    if any(x not in inventory or not inventory[x][2] for x in targets):
        raise ValueError("target must be an online known node")
    deficits={s:m-online[s] for s,m in sorted(minimums.items()) if online[s]<m}
    if deficits:
        return {"baseline_ok":False,"deficits":deficits,"waves":[],"unplaced":sorted(targets)}
    remaining=sorted(targets);waves=[]
    while remaining:
        selected=[];domains=set();removed=Counter()
        for name in remaining:
            domain,services,_=inventory[name]
            if len(selected)>=max_parallel:break
            if domain in domains:continue
            if any(online[s]-removed[s]-1<minimums[s] for s in services):continue
            selected.append(name);domains.add(domain);removed.update(services)
        if not selected:break
        waves.append({"targets":selected,"available_during_wave":{s:online[s]-removed[s] for s in sorted(minimums)}})
        remaining=[n for n in remaining if n not in selected]
    return {"baseline_ok":True,"deficits":{},"waves":waves,"unplaced":remaining}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        print(json.dumps(plan(x.get("nodes"),x.get("minimums"),x.get("targets"),x.get("max_parallel")),indent=2))
    except (OSError,ValueError):p.error("invalid maintenance inventory")
if __name__=="__main__":main()
