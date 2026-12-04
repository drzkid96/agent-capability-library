# Bring up the converter

### Linux

With a C compiler, make, shell, tar/xz, curl and sha256sum available:

```sh
sh src/bootstrap-libredwg.sh "$PWD/native-tools"
export PATH="$PWD/native-tools/bin:$PATH"
python -m pip install -r requirements.txt
dxf2dwg --version
dwg2dxf --version
```

The script builds the two programs against the unmodified GNU LibreDWG 0.15 source distribution. It checks the archive SHA-256 before unpacking. A second argument supplies an existing archive, so the build can run offline. Use a new installation prefix. On Windows obtain the official win64 release, extract its tools and runtime files together, and add that directory to PATH. Windows binaries were not run during validation.

### Air-gapped machine

On a connected machine matching the target operating system, architecture and Python ABI:

```sh
python -m pip download --only-binary=:all: -r requirements.txt -d wheels
```

Transfer this capability, the complete wheelhouse and the matching converter tools (or the source archive plus build prerequisites). On the offline target:

```sh
python -m pip install --no-index --find-links wheels -r requirements.txt
python examples/make_fixture.py fixture.dxf
python src/roundtrip.py fixture.dxf verified.zip --version r2000
```

A Linux binary built on a newer glibc may require symbols absent from an older machine. The wheelhouse must include transitive dependencies. Check both executable versions on the target before running the fixture.

### What gets measured

- Drawing defaults include insertion units and base, current dimension/text styles, DIMSCALE, DIMTXT, current layer, linetype, scale, angular settings and UCS axes/origin. Named blocks include base point, flags, insertion units, allowed scaling and allow-explode. A format's default value fills absent records, including allow-explode = 1 on the R2000 source. Legacy block extension data triggers review.
- Layer records include ACI and true color, flags, linetype, lineweight, plot toggle and the standard transparency XData. Simple linetype definitions include total length and ordered dash/gap lengths. Complex shape/text linetypes trigger review. Text styles include font and bigfont references, extended font data, height, width, obliquing and generation flags.
- For LINE check endpoints. For CIRCLE/ARC check center, radius and arc angles. For LWPOLYLINE check ordered XY, starting/ending widths, bulges, flags and elevation. For INSERT check block name, insertion, scales, rotation and array spacing. Common entity fields include color and transparency. TEXT and MTEXT include content, placement and selected alignment/display fields. MTEXT includes the effective WCS text direction, flow direction, line spacing and background fields. A zero or omitted MTEXT reference width both represent unbounded text.
- Layout records associate the paper-space block with its sheet name and compare stored plot-device and paper-size names, dimensions, units, margins, plot range, origin, rotation, scale and style-sheet name. A plot on the recipient's actual device checks the resulting page. The exact attributes are enumerated in `src/roundtrip.py`.
- Compare a multiset of normalized records within each owning block. The code rounds measured floating-point values to eight decimal places. This is decimal quantization, so numbers on different sides of a rounding boundary can compare unequal.
- Unknown entity types, selected extension-object classes, attached attributes, external references, column MTEXT, block/entity dictionaries and unmeasured entity XData signal review. The AI sketch compiler's SKETCH_ID application supports one string per object and is compared on readback. The `unmeasured` list names detected features. The separate `outside_comparison` list also applies to runs with zero differences. Complete symbol tables, draw order, handles, constraints, materials, native dynamic actions and the external files behind font/plot references need separate checks. A file with external assets must travel with its dependencies.
- Review `tool_messages` even for `checked-fields-match`. Encoder object-handle warnings occurred on the original synthetic fixture. A stable geometry inventory cannot explain or clear them.
- Each run creates fresh temporary directories and uses an atomic hard link to publish a new archive. Choose an output filesystem supporting hard links. Reusing an output filename is an error.

For a raw conversion, the native pair is `dxf2dwg --as r2000 -o output.dwg input.dxf` followed by `dwg2dxf -o readback.dxf output.dwg`. The checked Python path verifies the signature and inspects the returned drawing.

[GNU LibreDWG source and manual](https://www.gnu.org/software/libredwg/) · [Official 0.15 binaries and source](https://github.com/LibreDWG/libredwg/releases/tag/0.15) · [ezdxf ODA adapter reference](https://ezdxf.readthedocs.io/en/stable/addons/odafc.html)

The Python wrappers, fixtures and figures carry the package MIT license. GNU LibreDWG, ezdxf, pyproj and ODA software each retain their own terms. No third-party converter executable is embedded in this capability's source release.
