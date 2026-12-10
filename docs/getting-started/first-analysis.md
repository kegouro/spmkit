# First analysis

You can practise the image CLI offline with a synthetic surface, then repeat
the analysis on an experimental scan. Use an install from current source.
The published wheel and the source checkout contain different capabilities.

## Try it offline

From a writable directory, create a deterministic tilted patch in SPM-Kit's
NPZ interchange format. The coordinate extents are in m and the heights are in nm.

```bash
python - <<'PYCODE'
import numpy as np

y, x = np.indices((32, 48))
height_nm = 0.4 * x + 0.2 * y + 3 * np.cos(2 * np.pi * x / 12)
np.savez("practice.npz", z_data=height_nm, x_size_m=6e-6, y_size_m=4e-6, z_unit="nm")
PYCODE
spmkit info practice.npz
spmkit analyze practice.npz --channel Z-Axis --level plane --output practice-results
spmkit profile practice.npz --channel Z-Axis --x1 47 --y1 31 -o practice-results/profile.csv
```

Expect a 32 × 48 height channel spanning 6 × 4 µm. The output includes
roughness in nm, a profile in physical distance and a run manifest. The
manifest names the reader input, records its SHA-256 and preserves the
parameters and output categories.

## Work with a public experimental AFM scan

Download `AFM_raw_data_files.zip` from the [Lancaster deposit](https://doi.org/10.17635/lancaster/researchdata/743)
and extract `figure2b_04231728.0_00001.spm`. This is a demonstrated native
Nanoscope image variant. Use the capability reader in the snippet below.
The compact image registry used by `spmkit info` and `spmkit analyze` covers
`.nid`, `.nhf`, `.gwy` and the specific SPM-Kit `.npz` interchange.

```python
from spmkit.core.analysis import leveling, roughness
from spmkit.core.io import load_any

image, kind = load_any("figure2b_04231728.0_00001.spm", kind="image")
assert kind == "image"
height = image["Height"]
stats = roughness.statistics(leveling.plane_fit(height))
print(height.shape, height.x_range * 1e9, height.y_range * 1e9)
print(f"Sa = {stats.Sa * 1e9:.4f} nm, Sq = {stats.Sq * 1e9:.4f} nm, Sz = {stats.Sz * 1e9:.4f} nm")
```

Expect 512 × 512 pixels over about 38.91 × 38.91 nm. For this channel and
preprocessing, Sa ≈ 0.0359 nm, Sq ≈ 0.0456 nm and Sz ≈ 0.4543 nm.
The values describe this plane-subtracted image.

![Experimental AFM height before and after plane subtraction on a shared scale, followed by the levelled image on a finer scale](../assets/worked-examples/afm-plane-leveling.png)

*Height relative to each panel's mean. The third panel uses a finer scale to show
structure after levelling. Data by S. Jarvis and R. Young, Lancaster
University, CC BY. [Input identity and regeneration](../assets/worked-examples/README.md).*

To open this scan interactively, install `gui` and run
`spmkit gui figure2b_04231728.0_00001.spm`.

## Repeat the image CLI on your instrument file

The steps below assume a NanoSurf `.nid` with a spatial height channel.
Replace `scan.nid` and `Z-Axis` with your own filename and its exact channel.
Use `--direction` and `--group` when needed to distinguish duplicate names.

### 1. Inspect before computing

```bash
spmkit info scan.nid
```

The command reports the channels, scan direction, array shape, physical unit and
field of view. Copy the exact channel name; commands do not guess when the name
is wrong.

### 2. Run the declared pipeline

```bash
spmkit analyze scan.nid --channel Z-Axis --level plane --output results/
```

For `scan.nid`, this creates:

```text
results/
├── scan_roughness.csv
├── scan_roughness.json
├── scan_run_manifest.json
├── scan_kpfm.csv       # only when the configured CPD channel exists
└── scan_kpfm.json      # only when the configured CPD channel exists
```

`--level plane` subtracts a least-squares plane before computing Sa, Sq, Sz,
Ssk and Sku. Report that preprocessing choice with the result. Use
`--level none` only when an unlevelled height field is scientifically intended.

### 3. Check one result interactively

```bash
spmkit gui scan.nid
```

Fathom inspects the file, selects the compatible route and opens the relevant
perspective. In the Image perspective, verify channel, unit, field of view and
leveling before exporting a figure.

### 4. Preserve enough context

Keep the original file outside version control when its license or consent does
not permit redistribution. Preserve alongside the results:

- the file checksum and lawful source;
- `spmkit --version` and Python version;
- command or Fathom project/recipe;
- channel name and scan direction;
- field of view and physical units;
- preprocessing and model parameters;
- result files and interpretation limits.

An exported CSV without its channel, units and preprocessing is not a
reproducible analysis.

[:material-arrow-left: Installation](installation.md) ·
[:material-arrow-right: Fathom quick start](fathom-quick-start.md)
