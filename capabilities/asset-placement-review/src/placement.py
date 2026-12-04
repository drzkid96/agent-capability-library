"""Fit a 2-D similarity transform and withhold placements if independent controls miss."""
import argparse
import json
import math
from pathlib import Path


def point(row, key):
    values=row[key]
    if not isinstance(values,list) or len(values)!=2 or not all(type(x) in (int,float) and math.isfinite(x) for x in values):
        raise ValueError(f"{key} must contain two finite numbers")
    return complex(*values)


def solve(job):
    """Coordinates in two planar systems. Scale is target units per source unit."""
    limit=job["tolerance_target_units"]
    if type(limit) not in (int,float) or not math.isfinite(limit) or limit<=0:
        raise ValueError("provide a positive tolerance in target units")
    for key in ("source_grid","target_grid","target_unit"):
        if not isinstance(job.get(key),str) or not job[key].strip():
            raise ValueError(f"declare {key}")
    pairs=job["controls"]
    if any(p["role"] not in ("fit","check") for p in pairs):
        raise ValueError("control role must be fit or check")
    ids=[r["id"] for r in pairs]; sources=[point(r,"source") for r in pairs]
    targets=[point(r,"target") for r in pairs]
    if len(set(ids))!=len(ids) or len(set(sources))!=len(pairs) or len(set(targets))!=len(pairs):
        raise ValueError("control IDs and locations must be distinct")
    fit=[(point(r,"source"),point(r,"target")) for r in pairs if r["role"]=="fit"]
    checks=[r for r in pairs if r["role"]=="check"]
    if len(fit)<2 or not checks:
        raise ValueError("need at least two fit pairs and one independent check")
    n=len(fit)
    x0=sum(x for x,y in fit)/n
    y0=sum(y for x,y in fit)/n
    spread=sum(abs(x-x0)**2 for x,y in fit)
    if spread<=0:
        raise ValueError("coincident fit controls")
    rot=sum((x-x0).conjugate()*(y-y0) for x,y in fit)/spread
    if abs(rot)<=1e-15:
        raise ValueError("unusable scale")
    def mapped(x):
        return y0+rot*(x-x0)
    residuals=[{"id":r["id"],"role":r["role"],"error":abs(mapped(point(r,"source"))-point(r,"target"))} for r in pairs]
    accepted=all(r["error"]<=limit for r in residuals)
    assets=[]
    seen=set()
    for row in job["assets"]:
        ident=row["id"]
        if not isinstance(ident,str) or not ident or ident in seen:
            raise ValueError("each asset needs a unique text ID")
        seen.add(ident)
        pos=mapped(point(row,"source"))
        if accepted:
            assets.append({"id":ident,"target":[pos.real,pos.imag]})
    return {"status":"accepted" if accepted else "check-failed",
            "target_grid":job["target_grid"],"unit":job["target_unit"],"scale":abs(rot),
            "rotation_deg":math.degrees(math.atan2(rot.imag,rot.real)),
            "controls":residuals,"assets":assets}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("job",type=Path)
    a=p.parse_args()
    try:
        result=solve(json.loads(a.job.read_text()))
    except (OSError,TypeError,KeyError,ValueError) as exc:
        p.exit(1,f"invalid job: {exc}\n")
    print(json.dumps(result, indent=2, allow_nan=False))
    raise SystemExit(0 if result["status"]=="accepted" else 2)
