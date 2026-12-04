"""Build the browsable GitHub visual atlas and verify the generated assets."""
import hashlib
from html import escape
from pathlib import Path
import re
from PIL import Image
from render import CASES, ROOT, NATIVE, WORK, SUITES, FEATURE, steps

def embed(src,alt):
    return f'<a href="{src}"><img src="{src}" width="100%" alt="{escape(alt,quote=True)}"></a>'

def relative_assets(k):
    if k in WORK:
        return (f'../../capabilities/{k}/media/header.png',f'../../capabilities/{k}/media/walkthrough.gif')
    return 'banner.png','demo.gif'

def pages():
    gallery=['# Street Design Studio CAD visual atlas','',
        'Open a guide for its full-width banner, animated command flow, and source. Each suite features a command you can run after loading the suite.','',
        '[Individual commands](#individual-commands) · [Eight suites](#eight-suites) · [Companion workflows](#companion-workflows) · [Visual sources](build/README.md)','',
        '[![CPLAN — establish a working UCS](CPLAN/banner.png)](CPLAN/)','',
        '## Companion workflows','','| Workflow | What the example shows |','| --- | --- |']
    for k,v in WORK.items():
        gallery.append(f"| [{v['title']}]({k}/) | {v['description']} |")
    gallery+=['','## Eight suites','','| Suite | Featured command | Included command files |','| --- | --- | ---: |']
    for s,n in FEATURE.items():
        gallery.append(f"| [{s}]({s}/) | [{n}]({n}/) | {sum(v['suite']==s for v in NATIVE.values())} |")
    gallery+=['','## Individual commands','']
    for grp in dict.fromkeys(v['group'] for v in NATIVE.values()):
        gallery+=['### '+grp,'',' · '.join(f'[{k}]({k}/)' for k,v in NATIVE.items() if v['group']==grp),'']
    (ROOT/'visuals/README.md').write_text('\n'.join(gallery))
    for k,v in CASES.items():
        p=ROOT/'visuals'/k;p.mkdir(exist_ok=True);b,g=relative_assets(k)
        title=k if k not in WORK else v['title']
        detail=(p/'comparison.png')
        overview=[embed('comparison.png', f'{title}: original drawing above, command result below'), '',
                  '## Drawing before and after', ''] if detail.exists() else []
        lines=[f'# {title}','',embed(b,v['title']+' — '+v['group']),'',v['description'],'',
               *(['## Before and after', '', *overview] if detail.exists() else []),
               embed(g,'Source-guided animated walkthrough of '+title+' showing drafting interaction and resulting change.'),'',
               f'[Open full-size GIF]({g}) · [Open static banner]({b}) · [Open source](../../{v["source"]}) · [All visual guides](../)','']
        if k in WORK:
            lines+=['## Fixture transcript','','These commands ran against the included fixtures. The drawing panel illustrates the example.','']
            for run in v['runs']:
                lines+=['```sh',run['command'],'```','']
                if run['output']:lines+=['```text',run['output'],'```','']
                lines+=[f'Exit status {run["status"]}.','']
            if v.get('native'):
                lines+=['## Illustrated AutoCAD handoff','','The prompts below come from the distributed AutoLISP. This host sequence is illustrated separately from the executed shell example.','','```text',*[prefix+msg for prefix,msg,_ in v['native']],'```','']
        else:
            cmd=v['command']
            if k in SUITES:
                lines+=['## Commands in this suite','',' · '.join(f'[{n}](../{n}/)' for n,x in NATIVE.items() if x['suite']==k),'']
            lines+=['## Illustrated command path','','This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.','',
                    '```text',*[prefix+msg for prefix,msg,_ in steps(k,v)],'```','',
                    f'[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-{cmd.lower()}) · [Load the {v["suite"]} suite](../../autolisp/suites/{v["suite"]}.lsp)','']
        (p/'README.md').write_text('\n'.join(lines))
    root=ROOT/'README.md';r=root.read_text()
    if '(visuals/)' not in r:root.write_text(r.replace('# Agent Capability Library\n', '# Agent Capability Library\n\n[![Street Design Studio CAD visual atlas](visuals/CPLAN/banner.png)](visuals/)\n\n**[Browse all 150 illustrated guides](visuals/)**\n'))
    p=ROOT/'SDS-COMMANDS.md';t=p.read_text()
    def add(m):
        line=m.group();k=m[1]
        return line if 'visuals/' in line else line[:-2]+f' · [Watch](visuals/{k}/) |'
    t=re.sub(r'^\| \[([\w-]+)\.lsp\]\(autolisp/commands/[^\n]+ \|$',add,t,flags=re.M);p.write_text(t)
    p=ROOT/'autolisp/README.md';t=p.read_text()
    ref='[Watch the commands and suite examples](../visuals/)'
    if ref not in t:p.write_text(t.replace('# AutoLISP source files','# AutoLISP source files\n\n'+ref))
    p=ROOT/'WORKFLOWS.md';t=p.read_text()
    if '(visuals/)' not in t:p.write_text(t.replace('# Choose a CAD workflow','# Choose a CAD workflow\n\n[Watch the companion workflows](visuals/)'))
    for k in WORK:
        p=ROOT/'capabilities'/k;read=p/'README.md';t=read.read_text()
        ref=f'[Full-size walkthrough and fixture transcript](../../visuals/{k}/)'
        if ref not in t:read.write_text(t.rstrip()+'\n\n'+ref+'\n')
        m=p/'MANIFEST.sha256'; rows=[]
        for row in m.read_text().splitlines():
            _,name=row.split('  ',1)
            rows.append(hashlib.sha256((p/name).read_bytes()).hexdigest()+'  '+name)
        m.write_text('\n'.join(rows)+'\n')

def validate(keys=None, fast=False):
    seen=set();counts=[];durations=[]
    for key in (keys if keys is not None else CASES):
        folder=ROOT/'visuals'/key
        for path,w,h,animated in [(relative_assets(key)[0],1600,508,False),(relative_assets(key)[1],1440,810,True)]:
            data=(folder/path).read_bytes();digest=hashlib.sha256(data).digest()
            assert digest not in seen,(key,path);seen.add(digest)
            with Image.open(folder/path) as im:
                assert im.size==(w,h)
                if animated:
                    assert im.n_frames>=16 and im.info['loop']==0
                    duration=0
                    for idx in range(im.n_frames):
                        im.seek(idx)
                        duration += im.info.get('duration', 0)
                    if fast:
                        assert 2500 <= duration <= 8500, (key, duration)
                    durations.append(duration);counts.append(im.n_frames);im.load()
        t=(folder/'README.md').read_text()
        expected=2+(1 if (folder/'comparison.png').exists() else 0)
        assert t.count('width="100%"')==expected
    print(f'{len(counts)} guides, {len(seen)} distinct assets, GIFs with '
          f'{min(counts)}–{max(counts)} frames, '
          f'{min(durations)/1000:.1f}–{max(durations)/1000:.1f} sec.')
if __name__=='__main__':
    pages();validate()
