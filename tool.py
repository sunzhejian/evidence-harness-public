import json
def validate(evidence,claims):
    by_id={}
    for e in evidence:
        eid=e["id"]
        if not eid or eid in by_id:raise ValueError("invalid evidence id")
        by_id[eid]=e
    seen=set();report=[]
    for c in claims:
        cid=c["id"];issues=[]
        if not cid or cid in seen:issues.append("invalid or repeated claim id")
        seen.add(cid);refs=c.get("refs",[])
        if not isinstance(refs,list) or not refs:issues.append("no evidence");refs=[]
        for ref in refs:
            if ref not in by_id:issues.append("unknown evidence");continue
            e=by_id[ref]
            if e.get("topic")!=c.get("topic"):issues.append("topic mismatch")
            if e.get("status")!="supported":issues.append("evidence not supported")
        report.append({"id":cid,"status":"blocked" if issues else "reference-check-passed","issues":issues})
    return {"status":"blocked" if not report or any(r["issues"] for r in report) else "reference-check-passed","claims":report}
if __name__=="__main__":
    print(json.dumps(validate([{"id":"e1","topic":"synthetic","status":"supported"}],[{"id":"c1","topic":"synthetic","refs":["e1"]},{"id":"c2","topic":"synthetic","refs":["unknown"]}]),indent=2))
