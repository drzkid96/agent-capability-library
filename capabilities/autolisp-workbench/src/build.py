"""Build a single loadable revision from explicit, ordered source files."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from lspcheck import check


def build(manifest, destination):
    manifest,destination=Path(manifest).resolve(),Path(destination).resolve()
    root=manifest.parent
    spec=json.loads(manifest.read_text(encoding="utf-8"))
    names=spec["sources"]
    if not isinstance(names,list) or not names or not all(isinstance(n,str) for n in names):
        raise ValueError("sources must be an ordered nonempty list of filenames")
    paths=[(root/n).resolve() for n in names]
    if len(paths)!=len(set(paths)) or any(not p.is_relative_to(root) or p.suffix.lower()!=".lsp" for p in paths):
        raise ValueError("use distinct local .lsp files beneath the manifest")
    if destination in paths or destination.suffix.lower()!=".lsp":
        raise ValueError("choose a separate output .lsp")
    # Check exactly the bytes being assembled, even if a source is edited mid-build.
    with tempfile.TemporaryDirectory() as tmp:
        snapshots=[]
        chunks=[]
        for i,p in enumerate(paths):
            source=p.read_text(encoding="utf-8-sig")
            copy=Path(tmp)/f"{i}.lsp"
            copy.write_text(source,encoding="utf-8")
            snapshots.append(copy)
            chunks.append(source.rstrip()+"\n")
        findings=check(snapshots, spec.get("local_prefixes", []))
        if findings:
            for item in findings:
                item["file"]=names[int(Path(item["file"]).stem)]
            raise ValueError(json.dumps(findings,indent=2))
    code="\n".join(chunks)
    revision=hashlib.sha256(code.encode()).hexdigest()[:16]
    code += f'\n(princ "\\nBuild {revision} loaded.")\n(princ)\n'
    with destination.open("xb") as out:
        out.write(code.encode("utf-8"))
    return revision


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    try:
        print(build(a.manifest,a.output))
    except (OSError,KeyError,TypeError,ValueError) as exc:
        p.exit(1,f"build failed: {exc}\n")
