# File formats

SPM-Kit exposes a small built-in image registry and a broader capability-based
reader registry used by `load_any`. Optional adapters are named explicitly so
that dependency coverage is not mistaken for a native implementation.

| Extension or detection | Vendor/source | Images | Spectroscopy | Read | Write | Implementation | Optional dependency | Status and evidence | Limitations |
|---|---|---:|---:|---:|---:|---|---|---|---|
| `.nid` | NanoSurf classic | Yes | Yes | Yes | No | `core/io/nid.py` | None | Implemented; synthetic tests, byte tracing, and selected comparisons | Variants beyond demonstrated files remain unassessed |
| `.nhf` | NanoSurf HDF5 | Yes | No | Yes | No | `core/io/nhf.py` | `h5py` via `spmkit[hdf5]` | Experimental | Dataset layout varies; no broad public corpus |
| `.gwy` | Gwyddion | Yes | No | Yes | Yes | `core/io/gwy.py` | `gwyfile` via `spmkit[gwy]` | Implemented interoperability | Not a claim of feature parity or universal equivalence with Gwyddion |
| `.spm`; Nanoscope magic in numbered files | Bruker / Digital Instruments | Yes | No | Yes | No | `core/io/bruker_spm.py` | None | Partial; six demonstrated Nanoscope III files | Only demonstrated header/pixel variants; `.00N` family not broadly assessed |
| `.jpk-force`, `.jpk` | JPK | No | Single curve | Yes | No | `core/io/jpk.py` | None | Two profiles: direct scaling (legacy) and ForceScan 2.0 `lcd-info` indirection; synthetic fixtures + 10 real CC0 files (figshare 11637675.v3, campaign green); [reader walkthrough](https://github.com/kegouro/spmkit/blob/main/examples/jpk_forcescan2_reader_golden_path.md) | Other JPK metadata layouts (XML-era variants beyond the demonstrated set) unassessed; time not reconstructed |
| TIFF detected by JPK private tags | JPK export | No | Yes | Yes | No | `core/io/jpk_tiff.py` | `tifffile` via `spmkit[jpk]` | Experimental, content detected | Generic TIFF is not treated as JPK data |
| `.jpk-qi-data`, `.jpk-force-map`, `.jpk-qi-series` | JPK | Adapter-dependent | Yes | Yes | No | `core/io/afmformats_reader.py` | `afmformats` via `spmkit[afm]` | Experimental adapter path | Capability follows installed `afmformats` version |
| `.ibw` v5 (supported header) | Asylum / Igor Binary Wave | Yes | No | Yes | No | `core/io/igor_ibw.py` | None | Native, partial, with synthetic fixtures | Little-endian FP32 2D image stacks within the observed profile |
| Other supported `.ibw` variants | Asylum / Igor Binary Wave | Adapter-dependent | Adapter-dependent | Yes | No | `core/io/afmformats_reader.py` | `afmformats` via `spmkit[afm]` | Experimental adapter path | Variant coverage follows the installed adapter |
| `.h5` | Generic HDF5 through adapter | Adapter-dependent | Adapter-dependent | Yes | No | `core/io/afmformats_reader.py` | `afmformats` via `spmkit[afm]` | Experimental adapter path | `.h5` alone does not identify a vendor or scientific role |
| `.npz` | SPM-Kit Phantoms interchange | Yes | No | Yes | No | `core/io/npz.py` | None | Implemented for declared bundle keys | Not a generic NumPy archive reader |

## Which loader?

```python
from spmkit import load              # compact built-in image registry
from spmkit.core.io import load_any  # images or force data by capability
```

The compact registry dispatches `.nid`, `.nhf`, `.gwy` and SPM-Kit `.npz`.
`load_any` first inspects a registered reader and then loads the requested
`image` or `force` kind. It also performs content detection for JPK TIFF and
numbered Nanoscope files. Use this path or Fathom for native Bruker and the
supported IBW variants. The compact API and image CLI cover the four
extensions above.

For a runnable example, see [first image analysis](getting-started/first-analysis.md).

## NID force spectroscopy

Use `load_any(path, kind="force")` for force curves. Each branch uses the
measured Z-Axis Sensor and Deflection channels. `LineDim<i>Points` gives the
acquired length of row *i*. The rectangular channel returned by `load_nid`
preserves its storage width. On a force segment, `metadata["num_points"]`
records the acquired count and `metadata["stored_force_points"]` the storage
width. A separation channel with a different acquired length is omitted and
marked `length_mismatch`. The measured height and force remain available.

For the public `tests/validation/fixtures/force_foundation/spectroscopy.nid`,
the force and height arrays for 100 approach/retract pairs were compared
sample by sample with NSFopen 2.2.4. All 408,530 values agreed exactly.
The regression `test_public_nid_calibration_and_branch_pairing` checks the
reference digest offline. This tests decoding and header scaling on this file.
Experimental force accuracy depends on the calibration of the acquisition.
See [NID adhesion and force-step review](getting-started/nid-review.md).
[NSFopen 2.2.4](https://pypi.org/project/NSFopen/2.2.4/)

## Contributing a fixture

Do not attach a restricted instrument file to a public issue. A fixture proposal
should state the format and instrument family, acquisition mode, expected
channels and orientation, physical units, file checksum, redistribution license,
and whether sample identity may remain private. See the
[fixture contribution template](https://github.com/kegouro/spmkit/issues/new?template=file_format_fixture.yml).


## Native limited Igor Binary Wave reader

`spmkit.core.io.load_igor_ibw(path)` supports observed little-endian IBW v5
FP32 2D image stacks. It verifies header checksum, byte budgets, channel labels,
units and orientation. Unsupported versions, big-endian waves and other sample
types are rejected; an optional registered reader may handle those variants.
This is scoped format support with synthetic coverage, not universal Igor support.
