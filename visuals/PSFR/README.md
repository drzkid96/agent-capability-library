# PSFR

<a href="banner.png"><img src="banner.png" width="100%" alt="Find and replace in all open drawings — Place, format and revise annotation"></a>

Search and replace TEXT and MTEXT on paper layouts across open drawings, then rescan. A wildcard match replaces the whole string. A literal search replaces matching substrings.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of PSFR showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/PSFR.lsp#L153) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: PSFR
FIND text/wildcard pattern:
FIND text/wildcard pattern: CHECK DIMENSION
REPLACE with (blank = delete match):
REPLACE with (blank = delete match): VERIFY CLEARANCE
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psfr) · [Load the EASYTEXT suite](../../autolisp/suites/EASYTEXT.lsp)
