# How the visual atlas is made

The native command drawings adapt the public Easy AutoLISP Toolkit illustrations at revision `4c92c8d51de9ae9fdd75b7ce9bb07be357a6e316`. Its public-domain dedication is included in [the source package](../../autolisp/UNLICENSE.txt). Command names, prompts and worked paths were checked against the distributed LISP definitions. The animations reconstruct sample interactions. They are illustrated walkthroughs, not native AutoCAD recordings.

The 13 companion examples use shell commands and output captured from the published fixtures. Their drafting diagrams are schematic. The inventory example uses synthetic observations. The rotation-grip example uses a synthetic endpoint witness. Each individual visual page includes its source or fixture transcript.

The [SDS catalog](https://streetdesignstudio.github.io/cad/autolisp/) supplies the identity and command artwork. The banners use its [reversed wordmark](https://streetdesignstudio.github.io/brand/wordmark-reversed.svg) and Albert Sans, distributed with [its font license](OFL.txt). The diagrams, names and console type are rendered separately so the commands remain legible at full width.

Two instructional references informed the motion. Autodesk's [dynamic-input demonstration](https://www.autodesk.com/learn/ondemand/tutorial/dynamic-input-in-autocad) pairs cursor position with the current prompt. Lee Mac's [Dynamic Offset demonstration](https://www.lee-mac.com/dynamicoffset.html) keeps the selected geometry in view while the operation changes it. The atlas uses original rendered frames.

## Rebuild

Use Python 3.10+, Pillow, CairoSVG, system Cairo, and DejaVu Sans Mono. From this directory run:

```sh
python render.py --jobs 2
python pages.py
```

Pass case IDs to render just those guides, for example `python render.py CPLAN RCURVE xref-handoff`. Each banner is 1600 × 508. Each GIF is 1440 × 810, with operation-first storyboards, 75-millisecond action frames, minimal command-input holds, a stable palette, and an immediately visible result. The walkthroughs simulate CAD interactions; they are not AutoCAD captures. The renderer is in [motion.py](motion.py).
