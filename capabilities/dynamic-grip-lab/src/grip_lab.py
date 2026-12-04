"""Compile a rotation-grip exercise and measure a native exploded-line witness."""
import argparse
import json
import math
from pathlib import Path
import re


def spec_values(spec):
    name=spec["name"]
    if not isinstance(name,str) or not re.fullmatch(r"[A-Z][A-Z0-9_]{0,30}",name):
        raise ValueError("use an uppercase block identifier")
    length=spec["length"]
    angles=spec["angles_degrees"]
    if type(length) not in (float,int) or not math.isfinite(length) or length<=0:
        raise ValueError("length must be positive and finite")
    if not isinstance(angles,list) or len(angles)<2 or any(type(a) not in (int,float) or not math.isfinite(a) for a in angles):
        raise ValueError("provide at least two finite angle states")
    if len(set(a%360 for a in angles))!=len(angles):
        raise ValueError("angle states must be distinct modulo one turn")
    return name,length,angles


def compile_spec(spec):
    name,length,angles=spec_values(spec)
    # Native BLOCK/ENDBLK records build a plain definition in the current drawing.
    template=(Path(__file__).with_name("seed.lsp.in")).read_text()
    return (template.replace("@NAME@", name)
            .replace("@LENGTH@", str(float(length)))
            .replace("@TEST_STATES@", ", ".join(str(a) for a in angles)))


def witness(spec,observed,angle,tolerance=1e-6):
    _,length,angles=spec_values(spec)
    if not math.isfinite(angle) or not any(abs(math.remainder(angle-a,360))<1e-9 for a in angles) or not math.isfinite(tolerance) or tolerance<=0:
        raise ValueError("unknown test state or invalid tolerance")
    def point(key):
        p=observed[key]
        if len(p)!=2 or not all(type(x) in (int,float) and math.isfinite(x) for x in p):
            raise ValueError("expected finite XY pairs")
        return complex(*p)
    origin=point("base")
    a,b=point("start"),point("end")
    theta=math.radians(angle)
    expected=origin+length*complex(math.cos(theta),math.sin(theta))
    # Explode may reverse LINE endpoints.
    error=min(max(abs(a-origin),abs(b-expected)),max(abs(b-origin),abs(a-expected)))
    return {"state_degrees":angle,"max_endpoint_error":error,"match":error<=tolerance}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="mode",required=True)
    for mode in ("build","check"):
        s=sub.add_parser(mode)
        s.add_argument("spec",type=Path)
        if mode=="build":
            s.add_argument("output",type=Path)
        else:
            s.add_argument("witness",type=Path)
            s.add_argument("degrees",type=float)
    a=p.parse_args()
    try:
        spec=json.loads(a.spec.read_text())
        if a.mode=="build":
            source=compile_spec(spec)
            with a.output.open("x") as f: f.write(source)
        else:
            result=witness(spec,json.loads(a.witness.read_text()),a.degrees)
            print(json.dumps(result,indent=2))
            raise SystemExit(0 if result["match"] else 2)
    except (OSError,ValueError,TypeError,KeyError) as exc:
        p.exit(1,f"invalid input: {exc}\n")
