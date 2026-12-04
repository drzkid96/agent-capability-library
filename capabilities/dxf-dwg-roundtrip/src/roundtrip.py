"""Write a DWG, decode it again and compare documented geometry before delivery."""
import argparse
from collections import Counter
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

import ezdxf
from ezdxf.lldxf.const import DXFError

VERSIONS = {"r2000":b"AC1015", "r2004":b"AC1018", "r2007":b"AC1021",
            "r2010":b"AC1024", "r2013":b"AC1027", "r2018":b"AC1032"}
FIELDS = {
    "LINE":("start","end","thickness","extrusion"),
    "POINT":("location","thickness","extrusion"),
    "CIRCLE":("center","radius","thickness","extrusion"),
    "ARC":("center","radius","start_angle","end_angle","thickness","extrusion"),
    "TEXT":("text","insert","align_point","height","rotation","style","halign","valign",
            "width","oblique","text_generation_flag","extrusion"),
    "MTEXT":("text","insert","attachment_point","char_height","width","style","extrusion",
             "bg_fill","box_fill_scale","bg_fill_color","bg_fill_true_color"),
    "LWPOLYLINE":("flags","elevation","const_width","thickness","extrusion"),
    "INSERT":("name","insert","xscale","yscale","zscale","rotation","extrusion",
              "column_count","row_count","column_spacing","row_spacing"),
}
COMMON = ("layer","color","linetype","lineweight","true_color","ltscale","invisible")


def stable(value):
    if isinstance(value, (tuple,list)) or hasattr(value, "xyz"):
        return [stable(v) for v in value]
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("non-finite DXF value")
        rounded = round(value, 8)
        return int(rounded) if rounded.is_integer() else rounded
    return value


def prop(entity, name):
    return stable(entity.dxf.get_default(name))


def inventory(doc):
    records, unsupported = [], set()
    def add(*row):
        records.append(json.dumps(row, sort_keys=True, separators=(",",":")))
    for key in ("$INSUNITS","$INSBASE","$DIMSTYLE","$TEXTSTYLE","$CLAYER","$CELTYPE",
                "$LTSCALE","$MEASUREMENT","$ANGBASE","$ANGDIR","$LUNITS",
                "$UCSXDIR","$UCSYDIR","$UCSORG"):
        add("header",key,stable(doc.header.get(key)))
    for layer in doc.layers:
        add("layer",layer.dxf.name.casefold(),layer.dxf.color,layer.dxf.linetype.casefold(),
            layer.dxf.flags,prop(layer,"lineweight"))
    for block in doc.blocks:
        owner = block.name.casefold()
        add("block",owner,stable(block.block.dxf.base_point))
        if block.block.dxf.flags & 12:
            unsupported.add("external reference")
        for entity in block:
            kind = entity.dxftype()
            if kind not in FIELDS:
                unsupported.add(kind)
                add("unmeasured",owner,kind)
                continue
            fields = {k:prop(entity,k) for k in (*FIELDS[kind],*COMMON)}
            if kind == "LWPOLYLINE":
                fields["vertices"] = stable(list(entity.get_points("xyseb")))
            if kind == "MTEXT":
                fields["rotation_degrees"] = stable(entity.get_rotation())
                if entity.has_columns:
                    unsupported.add("MTEXT columns")
            if kind == "INSERT" and entity.attribs:
                unsupported.add("attached ATTRIB records")
            apps=set(entity.xdata.data) if entity.xdata else set()
            if "SKETCH_ID" in apps:
                tags=entity.get_xdata("SKETCH_ID")
                if len(tags)==1 and tags[0].code==1000:
                    fields["sketch_id"]=tags[0].value
                else:
                    unsupported.add("unexpected SKETCH_ID payload")
            if entity.has_extension_dict or apps-{"SKETCH_ID"}:
                unsupported.add("entity extension data")
            add("entity",owner,kind,fields)
    for layout in doc.layouts:
        add("layout",layout.name.casefold(),layout.block_record.dxf.name.casefold())
    for obj in doc.objects:
        if obj.dxftype() in {"ACAD_PROXY_OBJECT","ACDB_EVALUATION_GRAPH","FIELD","XRECORD"}:
            unsupported.add(obj.dxftype())
    return Counter(records), sorted(unsupported)


def compare(before, after):
    a,ua=inventory(before)
    b,ub=inventory(after)
    missing,added=a-b,b-a
    return dict(missing=sum(missing.values()), added=sum(added.values()),
                missing_examples=list(missing.elements())[:8], added_examples=list(added.elements())[:8],
                unmeasured=sorted(set(ua+ub)))


def run_tool(args, cwd):
    result=subprocess.run(args, cwd=cwd, capture_output=True, timeout=180, check=False)
    if result.returncode:
        raise ValueError(f"{Path(args[0]).name} exited {result.returncode}: "
                         +result.stderr.decode(errors="replace")[-800:])
    text = result.stderr.decode(errors="replace").strip()
    # CLI output may contain paths to the working directory. Keep packaged diagnostics relative.
    return text.replace(str(cwd), ".")[:6000]


def convert(source, archive, version, backend="libredwg", review=False):
    source, archive = Path(source).resolve(), Path(archive).resolve()
    if source.suffix.lower()!=".dxf" or archive.suffix.lower()!=".zip":
        raise ValueError("expected a DXF input and a new ZIP output")
    if archive.exists():
        raise FileExistsError(archive.name)
    before=ezdxf.readfile(source)
    with tempfile.TemporaryDirectory(dir=archive.parent) as tmp:
        root=Path(tmp)
        src, dwg, back = (root/"in",root/"native",root/"back")
        for folder in (src,dwg,back):
            folder.mkdir()
        shutil.copyfile(source,src/"drawing.dxf")
        binary,decoded=dwg/"drawing.dwg",back/"drawing.dxf"
        if backend=="libredwg":
            calls = [["dxf2dwg","--as",version,"-o",str(binary),str(src/"drawing.dxf")],
                     ["dwg2dxf","-o",str(decoded),str(binary)]]
        else:
            calls=[["ODAFileConverter",str(a),str(b),"ACAD"+version[1:],kind,"0","1",pattern]
                   for a,b,kind,pattern in [(src,dwg,"DWG","*.dxf"),(dwg,back,"DXF","*.dwg")]]
        chatter=[run_tool(call, root) for call in calls]
        # Some converters capitalize file extensions on case-sensitive systems.
        def output(folder, suffix):
            found=[p for p in folder.iterdir() if p.name.lower()=="drawing."+suffix]
            if len(found)!=1:
                raise ValueError(f"expected one .{suffix} output")
            return found[0]
        binary,decoded=output(dwg,"dwg"),output(back,"dxf")
        with binary.open("rb") as f:
            if f.read(6)!=VERSIONS[version]:
                raise ValueError("DWG signature differs from requested version")
        after=ezdxf.readfile(decoded)
        delta=compare(before,after)
        audit=after.audit()
        clean=not any((delta["missing"],delta["added"],delta["unmeasured"],audit.errors,audit.fixes))
        report=dict(status="checked-fields-match" if clean else "review-required",backend=backend,
                    version=version,decoder_audit_errors=len(audit.errors),decoder_audit_fixes=len(audit.fixes),
                    tool_messages=chatter,tool_messages_need_review=any(chatter),comparison=delta)
        if clean or review:
            package=root/"result.zip"
            with zipfile.ZipFile(package,"w",zipfile.ZIP_DEFLATED) as z:
                z.write(binary,"drawing.dwg")
                z.write(decoded,"readback.dxf")
                z.writestr("report.json",json.dumps(report,indent=2)+"\n")
            os.link(package,archive)  # atomic create-if-absent, on the same filesystem
        return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("archive",type=Path)
    p.add_argument("--version",choices=VERSIONS,default="r2000")
    p.add_argument("--backend",choices=["libredwg","oda"],default="libredwg")
    p.add_argument("--keep-for-review",action="store_true")
    a=p.parse_args()
    try:
        report=convert(a.source,a.archive,a.version,a.backend,a.keep_for_review)
    except (OSError, ValueError, subprocess.TimeoutExpired, DXFError) as exc:
        p.exit(1,f"conversion failed: {exc}\n")
    print(json.dumps(report,indent=2))
    return 0 if report["status"]=="checked-fields-match" else 2


if __name__=="__main__":
    sys.exit(main())
