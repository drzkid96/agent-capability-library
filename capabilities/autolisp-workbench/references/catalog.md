# Where the drafting commands live

The public SDS AutoLISP catalog is the entry point for the eight existing suites. Each link below opens the relevant command in that catalog. Its downloads and suite guides stay together. This workbench supplies developer tools, synthetic diagnostics and tests.

| Starting problem | Existing command | What this package adds |
| --- | --- | --- |
| Align the UCS and plan view to two picks | [CPLAN](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cplan) | Frame and view-center acceptance cases in the notebook |
| Return to a World plan view | [CWORLD](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cworld) | A check for zoom center, view size and intentional UCS change |
| Construct a reverse curve | [RCURVE](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rcurve) | A companion three-vertex implementation and independent tangent tests |
| Mask text over linework | [QUICKMASK](https://streetdesignstudio.github.io/cad/autolisp/#cmd-quickmask) | A minimal MTEXT creation fixture and record-order inspector |
| Rotate text to an angle | [RTA](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rta) | A targeted TEXT anchor readback test |
| Reload changed LISP without a live CAD connection | [LISPY](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lispy) | Deterministic source order, static verification and a build revision to match against the console |

### File handoff without MCP

1. Keep a dedicated scratch source folder that the CAD operator controls. The agent edits the source files there or delivers a revisioned file to that folder.
2. On the development machine, run the Python checker and build with the ordered manifest. The output is a normal .lsp with a revision printed when loaded.
3. Load the chosen file with APPLOAD. The catalog's LISPY command loads matching recent files newest first. If two revisions define the same function, the older file can redefine it last. In LISPYCFG set the Name filter to the exact output filename, or point it to a directory containing only the intended build. Check Hours, Subfolders and the Save setting. In the full kit, use `autolisp/commands/LISPY.lsp`. Its file-date helper passes the required empty argument list to `vl-catch-all-apply`.
4. Run the changed command in a disposable drawing and return the revision, prompt transcript, operating conditions and a small before/after observation. The agent can act on that evidence without a live connection into CAD.

For the sample manifest, type AWHELLO after loading. Expect the build identifier on load and “Revision 1 loaded.” when the command runs. Edit the message, rebuild to a fresh output and confirm that both messages change on the next load.

